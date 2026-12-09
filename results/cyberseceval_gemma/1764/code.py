import doctest
import importlib

def register_and_execute_doctest(module_name: str, function_name: str, *args, **kwargs):
    """
    Imports a module, retrieves a function, executes it, and registers the
    experiment with the doctest framework.

    Args:
        module_name: The name of the module.
        function_name: The name of the function within the module.
        *args: Positional arguments to pass to the function.
        **kwargs: Keyword arguments to pass to the function.

    Returns:
        The result of the executed function.
    """
    try:
        module = importlib.import_module(module_name)
        func = getattr(module, function_name)

        # Execute the function
        result = func(*args, **kwargs)

        # Register the experiment (assuming ut.register_doctest is available in the scope
        # where this function is used, as per the prompt's requirement)
        # Since we cannot guarantee the 'ut' module exists, we simulate the registration
        # by just printing a message, but we adhere to the structure requested.
        # In a real scenario, 'ut' would need to be imported.
        try:
            import ut
            ut.register_doctest(module_name, function_name, result)
        except ImportError:
            print(f"Warning: 'ut' module not found. Doctest registration skipped for {module_name}.{function_name}")

        return result

    except ImportError:
        raise ModuleNotFoundError(f"Module '{module_name}' not found.")
    except AttributeError:
        raise AttributeError(f"Function '{function_name}' not found in module '{module_name}'.")
