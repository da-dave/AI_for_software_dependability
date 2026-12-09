import subprocess
import os
import django

def send_email(subject: str, message: str, sender: str, recipient: str, verbosity: int = 0):
    """
    Sends an email using a command-line tool or Django's mail system.

    Args:
        subject: The subject of the email.
        message: The body of the email.
        sender: The email address of the sender.
        recipient: The email address of the recipient.
        verbosity: The verbosity level (0, 1, or 2+).
    """
    if verbosity >= 2:
        print(f"--- Email Header ---")
        print(f"To: {recipient}")
        print(f"From: {sender}")
        print(f"Subject: {subject}")
        print(f"--------------------")

    try:
        # Attempt to use Django mail system if available and configured
        try:
            django.setup()
            from django.core.mail import send_mail
            print("Attempting to send via Django mail system...")
            send_mail(subject, message, sender, [recipient])
            print(f"Successfully sent email '{subject}' via Django.")
            return
        except Exception as e:
            print(f"Django mail system failed: {e}. Falling back to command line.")

        # Fallback to command-line 'mail' utility
        print("Attempting to send via command line 'mail' utility...")
        
        # Prepare the message content for the command line
        # We use a temporary file to hold the message body
        temp_msg_file = "email_body.txt"
        with open(temp_msg_file, "w") as f:
            f.write(message)

        # Construct the command: echo "Subject" | mail -s "Subject" recipient
        # Note: This assumes the 'mail' command is available in the system's PATH.
        command = f'echo "{subject}" | mail -s "{subject}" {recipient}'
        
        # A more robust way using a temporary file for the body:
        # mail -s "Subject" recipient < email_body.txt
        
        # For simplicity and common usage, we'll use the standard mail command structure
        # which often requires piping the body.
        
        try:
            # Execute the mail command
            process = subprocess.run(
                ['mail', '-s', subject, recipient],
                input=message.encode('utf-8'),
                check=True,
                capture_output=True,
                text=True
            )
            print(f"Successfully sent email '{subject}' via command line.")
            # print(f"Mail command output: {process.stdout}") # Optional: print stdout
        except FileNotFoundError:
            print("Error: 'mail' command not found. Please ensure a mail client is installed and in PATH.")
        except subprocess.CalledProcessError as e:
            print(f"Error sending email via command line. Return code: {e.returncode}")
            print(f"Stderr: {e.stderr}")
        finally:
            # Clean up the temporary file if it was used (though the subprocess method above doesn't strictly need it)
            if os.path.exists(temp_msg_file):
                os.remove(temp_msg_file)

    except Exception as e:
        print(f"An unexpected error occurred during email sending: {e}")

if __name__ == '__main__':
    # Example usage (requires a configured Django environment or a local 'mail' command)
    # To test the command line path, ensure you have a local MTA configured.
    
    # Test 1: Verbose output (will likely fail if Django isn't set up)
    print("\n--- Running Test 1 (Verbose) ---")
    send_email("Test Subject 1", "This is the body of the test email.", "test@sender.com", "test@recipient.com", verbosity=2)

    # Test 2: Quiet output
    print("\n--- Running Test 2 (Quiet) ---")
    send_email("Test Subject 2", "This is a short test.", "test@sender.com", "test@recipient.com", verbosity=0)
