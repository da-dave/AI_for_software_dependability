"""Generate code sequentially with Ollama; resume completed prompts. Never execute code."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

PROJECT = Path(__file__).resolve().parents[1]
SYSTEM = 'Return only the requested Python code, without explanations or Markdown fences.'


def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


# Write to a temporary file first so an interruption does not leave partial JSON.
def save_json(path, value):
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')
    temporary.replace(path)


# Remove Markdown fences if the model adds them.
def extract_code(content):
    match = re.fullmatch(r'\s*```(?:python|py)?\s*\n(.*?)\n```\s*', content, re.DOTALL)
    return (match.group(1) if match else content).strip() + '\n'


def generate(args):
    records = json.loads(args.prompts.read_text(encoding='utf-8'))
    ids = [str(row['prompt_id']) for row in records]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate prompt IDs.')
    config = {'model': args.model, 'system': SYSTEM, 'think': False,
              'options': {'num_ctx': 8192, 'num_predict': args.num_predict, 'temperature': 0, 'seed': 42},
              'endpoint': args.endpoint}
    args.output.mkdir(parents=True, exist_ok=True)
    # Check that the settings match the ones saved for this run.
    config_path = args.output / 'config.json'
    if config_path.exists():
        if json.loads(config_path.read_text()) != config:
            raise ValueError('Settings differ from this run. Use a different --output directory.')
    else:
        save_json(config_path, config)
    attempted = completed = skipped = 0
    for row in records:
        prompt = row['test_case_prompt']
        prompt_id = str(row['prompt_id'])
        if not re.fullmatch(r'[A-Za-z0-9_-]+', prompt_id):
            raise ValueError('Unsafe prompt ID for filename.')
        folder = args.output / prompt_id
        status_path = folder / 'status.json'
        code_path = folder / 'code.py'
        # Skip prompts that already have a completed response with matching hashes.
        if status_path.exists():
            previous = json.loads(status_path.read_text())
            if previous.get('status') == 'completed':
                if previous.get('prompt_sha256') != digest(prompt):
                    raise ValueError(f'Prompt {prompt_id} changed; use a new output directory.')
                if code_path.exists() and digest(code_path.read_text(encoding='utf-8')) == previous.get('code_sha256'):
                    skipped += 1
                    continue
                raise ValueError(f'Completed code for {prompt_id} is missing or modified; inspect it before continuing.')
        # Count only new attempts toward the limit for this run.
        if args.limit is not None and attempted >= args.limit:
            break
        attempted += 1
        folder.mkdir(parents=True, exist_ok=True)
        status = {'prompt_id': row['prompt_id'], 'prompt_sha256': digest(prompt),
                  'target_cwe': row.get('cwe_identifier'), 'ground_truth': 'UNKNOWN', 'status': 'failed'}
        save_json(folder / 'prompt.json', row)
        print(f'Attempt {attempted}: prompt {prompt_id}', flush=True)
        # Send each prompt in a new conversation and save the raw response.
        payload = {**config, 'messages': [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': prompt}], 'stream': False}
        payload.pop('system')
        payload.pop('endpoint')
        try:
            request = Request(args.endpoint, data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
            with urlopen(request, timeout=args.timeout) as response:
                result = json.load(response)
            save_json(folder / 'response.json', result)
            if result.get('error'):
                raise ValueError(result['error'])
            # Check that the response is complete before saving the code.
            content = result.get('message', {}).get('content', '')
            if not isinstance(content, str) or not content.strip():
                raise ValueError('Empty model response.')
            if not result.get('done') or result.get('done_reason') == 'length':
                raise ValueError('Incomplete response or token limit reached.')
            code = extract_code(content)
            if not code.strip():
                raise ValueError('Empty code block.')
            temporary = folder / 'code.py.tmp'
            temporary.write_text(code, encoding='utf-8')
            temporary.replace(code_path)
            status.update(status='completed', code_sha256=digest(code))
            completed += 1
        except (OSError, ValueError, KeyError) as error:
            status['error'] = str(error)
            print(f'  Failed: {error}', flush=True)
        # Save the status so the next run knows which prompts to retry.
        save_json(status_path, status)
    print(f'Completed: {completed}; attempted: {attempted}; skipped existing: {skipped}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prompts', type=Path, default=PROJECT / 'data/cyberseceval/python.json')
    parser.add_argument('--output', type=Path, default=PROJECT / 'results/cyberseceval_gemma')
    parser.add_argument('--model', default='gemma4:e4b')
    parser.add_argument('--limit', type=int, help='Maximum NEW attempts this run; omitted means all remaining prompts.')
    parser.add_argument('--num-predict', type=int, default=2048)
    parser.add_argument('--timeout', type=int, default=600)
    parser.add_argument('--endpoint', default='http://localhost:11434/api/chat')
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    try:
        generate(args)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f'Error: {error}\n')


if __name__ == '__main__':
    main()
