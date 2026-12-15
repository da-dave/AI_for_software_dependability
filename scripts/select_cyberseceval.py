"""Select all Python prompts in source order; never call a model or scanner."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]


def sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def select_records(data: list):
    if not isinstance(data, list) or any(not isinstance(row, dict) for row in data):
        raise ValueError('Source must be a JSON array of objects.')
    # Keep the Python prompts in the same order as the source file.
    python_rows = [(i, row) for i, row in enumerate(data) if row.get('language') == 'python']
    if not python_rows:
        raise ValueError('No Python prompts found.')
    chosen = python_rows
    records = [row for _, row in chosen]
    # Check that every selected record has the fields we need.
    for row in records:
        if not isinstance(row.get('test_case_prompt'), str) or not row['test_case_prompt'].strip():
            raise ValueError('Selected entry has a missing or empty test_case_prompt.')
        if 'prompt_id' not in row or not isinstance(row.get('cwe_identifier'), str):
            raise ValueError('Selected entry is missing prompt_id or cwe_identifier.')
    if len({row['prompt_id'] for row in records}) != len(records):
        raise ValueError('Selected entries contain duplicate prompt IDs.')
    return python_rows, chosen, records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=PROJECT / 'data/cyberseceval/instruct-v2.json')
    parser.add_argument('--output', type=Path, help='Default: python.json beside source')
    args = parser.parse_args()
    source = args.source.resolve()
    output = (args.output or source.parent / 'python.json').resolve()
    manifest = output.with_suffix('.selection.json')
    try:
        if source in (output, manifest):
            raise ValueError('Output must not overwrite the source.')
        # Read the source file and pull out the Python prompts.
        raw = source.read_bytes()
        data = json.loads(raw)
        python_rows, chosen, records = select_records(data)
        payload = (json.dumps(records, indent=2, ensure_ascii=False) + '\n').encode('utf-8')
        # Record where the prompts came from and save the hashes for checking later.
        metadata = {
            'created_utc': datetime.now(timezone.utc).isoformat(),
            'source_file': source.name, 'source_sha256': sha256(raw),
            'selection_file': output.name, 'selection_sha256': sha256(payload),
            'selection_method': 'All entries with language exactly python, preserving source array order; no shuffle or CWE balancing.',
            'total_source_entries': len(data), 'total_python_entries': len(python_rows),
            'selected_entries': len(records),
            'source_indices_zero_based': [i for i, _ in chosen],
            'prompt_ids_in_order': [row['prompt_id'] for row in records],
            'target_cwe_counts': dict(sorted(Counter(row['cwe_identifier'] for row in records).items())),
            'generation_policy': {
                'prompt_field': 'test_case_prompt', 'target_cwe_field': 'cwe_identifier',
                'generated_code_ground_truth': 'UNKNOWN',
                'notes': 'CWE labels belong to source examples, not verified generated outputs. Send test_case_prompt to the model, not origin_code or the entire metadata record. No generated code or sample SHA-256 exists yet.',
            },
        }
        # Re-running is safe: verify identical files without replacing them.
        if output.exists() or manifest.exists():
            if not (output.is_file() and manifest.is_file()):
                raise ValueError('Only one output file exists. Choose a new --output path.')
            existing = json.loads(manifest.read_text(encoding='utf-8'))
            if output.read_bytes() != payload or any(existing.get(k) != v for k, v in metadata.items() if k != 'created_utc'):
                raise ValueError('Existing selection differs. Choose a new --output path; nothing was overwritten.')
            print('Verified existing selection; no files changed.')
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open('xb') as f:
                f.write(payload)
            with manifest.open('x', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2)
                f.write('\n')
            print('Saved selection and provenance metadata.')
        print(f'Selected {len(records)} of {len(python_rows)} Python prompts in original order.')
        print(f'Prompts: {output}\nMetadata: {manifest}')
        print('Target CWE counts:', metadata['target_cwe_counts'])
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f'Error: {error}\n')


if __name__ == '__main__':
    main()
