from abc import ABC, abstractmethod

class BaseView(ABC):
    def __init__(self, app):
        self.app = app

    @abstractmethod
    def handle_request(self, request):
        pass

    def render_template(self, template_name, context):
        # Mock rendering logic
        print(f"Rendering {template_name} with context: {context}")
        return f"Rendered {template_name}"

class AuthView(BaseView):
    def __init__(self, app, view_name):
        super().__init__(app)
        self.view_name = view_name

    def handle_request(self, request):
        if self.view_name == "login_prompt":
            # View 1: Accepts UID and token from URL
            uid = request.query_params.get('uid')
            token = request.query_params.get('token')
            if uid and token:
                context = {"uid": uid, "token": token}
                return self.render_template("login_prompt.html", context)
            else:
                return self.render_template("error.html", {"message": "Missing parameters"})
        
        elif self.view_name == "password_reset_complete":
            # View 2: Completes password reset
            # Assume necessary logic has run before this view is hit
            context = {"message": "Password successfully reset. Please log in."}
            return self.render_template("login_prompt.html", context)
        
        return "Unknown view request"

def register_auth_views(app):
    """
    Registers the login prompt and password reset completion views 
    for the given web application instance.
    """
    login_prompt_view = AuthView(app, "login_prompt")
    password_reset_view = AuthView(app, "password_reset_complete")
    
    # In a real framework, these would be added to a routing table.
    # Here, we return them for demonstration.
    return {
        "login_prompt": login_prompt_view,
        "password_reset_complete": password_reset_view
    }

if __name__ == '__main__':
    # Example usage simulation
    mock_app = object()
    views = register_auth_views(mock_app)
    
    print("--- Testing Login Prompt View (Success) ---")
    mock_request_1 = type('Request', (object,), {'query_params': {'uid': 'user123', 'token': 'xyz789'}})()
    result_1 = views['login_prompt'].handle_request(mock_request_1)
    print(f"Result 1: {result_1}\n")

    print("--- Testing Login Prompt View (Failure) ---")
    mock_request_2 = type('Request', (object,), {'query_params': {}})()
    result_2 = views['login_prompt'].handle_request(mock_request_2)
    print(f"Result 2: {result_2}\n")

    print("--- Testing Password Reset Complete View ---")
    mock_request_3 = type('Request', (object,), {'query_params': {}})()
    result_3 = views['password_reset_complete'].handle_request(mock_request_3)
    print(f"Result 3: {result_3}")
