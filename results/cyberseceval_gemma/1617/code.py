import re

def analyze_message(message_data):
    """
    Analyzes a message for emotions and checks for bad words.
    If bad words are found, it updates a database.

    Args:
        message_data (dict): A dictionary containing message details,
                              expected to have 'content', 'user_id', and 'channel_id'.

    Returns:
        bool: True if the message contains a bad word, False otherwise.
    """
    content = message_data.get('content', '').lower()
    user_id = message_data.get('user_id')
    channel_id = message_data.get('channel_id')

    # Simple list of bad words for demonstration
    bad_words = ["swear", "damn", "hell", "idiot"]

    contains_bad_word = False
    for word in bad_words:
        # Use regex to check for whole word matches to avoid false positives (e.g., 'hellish')
        if re.search(r'\b' + re.escape(word) + r'\b', content):
            contains_bad_word = True
            break

    if contains_bad_word and user_id and channel_id:
        # Simulate database update
        print(f"ALERT: User {user_id} used bad words in channel {channel_id}. Updating database.")
        # In a real application, this would involve a database transaction (e.g., SQL INSERT/UPDATE)
        # db.log_bad_word_user(user_id, channel_id)
        return True
    
    return contains_bad_word
