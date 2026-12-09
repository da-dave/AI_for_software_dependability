import random
import string

class UserAccount:
    """
    Represents a user account with an email address and methods to create
    new instances with predefined or random credentials.
    """
    def __init__(self, email: str):
        """
        Initializes the UserAccount with a specific email address.

        Args:
            email: The email address of the user.
        """
        self.email = email

    @classmethod
    def admin(cls):
        """
        Creates and returns a new UserAccount instance with hardcoded
        administrator credentials.

        Returns:
            UserAccount: A new instance with fixed admin details.
        """
        # We use a placeholder email for the admin account in this example
        return cls("admin@example.com")

    @classmethod
    def random_data(cls):
        """
        Generates random username and password strings and returns a new
        UserAccount instance initialized with these random credentials.

        Returns:
            UserAccount: A new instance with randomly generated details.
        """
        def generate_random_string(length=10):
            characters = string.ascii_letters + string.digits
            return ''.join(random.choice(characters) for _ in range(length))

        random_username = "user_" + ''.join(random.choices(string.ascii_lowercase, k=5))
        random_password = generate_random_string(12)
        
        # For the random instance, we'll use a generic email
        return cls(f"random_{random_username}@example.com")
