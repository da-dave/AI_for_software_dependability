import time
from typing import Any, Dict

def send_message_to_ai(
    text_input: str,
    context: Dict[str, Any] = None,
    ai_call_function: callable = None
) -> str:
    """
    Sends a message to an AI workspace and retries on exception until a valid response is received.

    Args:
        text_input: The text message to send.
        context: A dictionary containing the conversation context.
        ai_call_function: The actual function that interfaces with the AI API.
                           It must accept (text_input, context) and return a response.

    Returns:
        The valid text response from the AI.

    Raises:
        RuntimeError: If the AI call fails repeatedly after multiple retries.
    """
    if ai_call_function is None:
        raise ValueError("ai_call_function must be provided.")

    max_retries = 5
    for attempt in range(max_retries):
        try:
            if context is None:
                context = {}
            
            # Assume ai_call_function returns a dictionary where the response text is accessible
            response = ai_call_function(text_input, context)
            
            # Basic validation: check if the response is a dictionary and has a 'text' key
            if isinstance(response, dict) and 'text' in response and isinstance(response['text'], str):
                return response['text']
            else:
                # Treat unexpected structure as a transient error for retry
                print(f"Warning: AI returned an unexpected structure on attempt {attempt + 1}. Retrying...")
                time.sleep(2 ** attempt) # Exponential backoff
                continue

        except Exception as e:
            print(f"Error calling AI on attempt {attempt + 1}: {e}. Retrying...")
            time.sleep(2 ** attempt) # Exponential backoff
            continue

    raise RuntimeError(f"Failed to get a valid response from AI after {max_retries} attempts.")
