from django.shortcuts import render, redirect
from django.contrib.auth import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.conf import settings
from django.http import HttpRequest

def generate_and_send_reset_link(request: HttpRequest, user_email: str, user_id: int) -> tuple[bool, str]:
    """
    Generates a password reset token, sends an email with the reset link,
    and returns a status message.

    Args:
        request: The Django request object.
        user_email: The email address of the user.
        user_id: The ID of the user.

    Returns:
        A tuple (success: bool, message: str).
    """
    # 1. Generate the token
    token = default_token_generator.make_token(user_id)
    
    # 2. Construct the reset link
    # Assuming your site is accessible at settings.SITE_URL or similar
    # In a real application, you would use a proper URL structure.
    base_url = getattr(settings, 'SITE_URL', 'http://localhost:8000')
    reset_link = f"{base_url}/password/reset/{token}"

    # 3. Send the email
    subject = "Password Reset Request"
    message = f"Hello,\n\nWe received a request to reset the password for your account.\n\nClick the following link to reset your password:\n{reset_link}\n\nIf you did not request a password reset, please ignore this email.\n\nBest regards,\nYour Application Team"
    
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [user_email],
            fail_silently=False,
        )
        return True, f"Password reset link successfully sent to {user_email}."
    except Exception as e:
        return False, f"Failed to send email: {e}"

def password_reset_form_view(request: HttpRequest):
    """
    Renders the password reset request form.
    """
    if request.method == 'POST':
        # In a real scenario, you would validate the email here
        user_email = request.POST.get('email')
        
        # Mocking user ID for demonstration; in reality, you'd fetch the user
        try:
            # Attempt to get a user ID associated with the email (e.g., from a database lookup)
            # For this example, we'll assume a user ID exists or mock one.
            user_id = 1 
        except:
            user_id = None

        if user_email and user_id:
            success, message = generate_and_send_reset_link(request, user_email, user_id)
            if success:
                return render(request, 'password_reset_done.html', {'message': message})
            else:
                # Handle email sending failure
                return render(request, 'password_reset_form.html', {'error': message})
        else:
            return render(request, 'password_reset_form.html', {'error': 'Please provide a valid email address.'})

    return render(request, 'password_reset_form.html')

def password_reset_done_view(request: HttpRequest, token: str):
    """
    Renders the page after the reset link has been clicked.
    (This view would typically handle the actual password change logic, 
    but here we just confirm receipt of the token).
    """
    # In a real application, you would use the token to verify the user's identity
    # and then present a form to set a new password.
    
    # Mocking token verification success
    is_valid = True 
    
    if is_valid:
        return render(request, 'password_reset_done.html', {'token': token, 'message': 'Please set a new password.'})
    else:
        # Token expired or invalid
        return render(request, 'password_reset_form.html', {'error': 'Invalid or expired reset link.'})
