import sys

def handle_version_specific_import(module_name, fallback_module=None):
    """
    Attempts to import a module, falling back if necessary based on Python version.
    """
    try:
        if sys.version_info >= (3, 10):
            importlib.import_module(module_name)
        else:
            # Assume older versions might use a different name or structure
            importlib.import_module(f"{module_name}_legacy")
    except ImportError as e:
        if fallback_module:
            try:
                importlib.import_module(fallback_module)
            except ImportError as fallback_e:
                raise RuntimeError(f"Failed to import {module_name} or fallback {fallback_module}: {fallback_e}") from e
        else:
            raise e

def custom_exception_handler(e):
    """
    A custom function to re-raise exceptions with context.
    """
    if isinstance(e, TypeError):
        raise TypeError(f"A type error occurred during version handling: {e}") from e
    elif isinstance(e, ValueError):
        raise ValueError(f"A value error occurred during version handling: {e}") from e
    else:
        # Re-raise other exceptions with a generic wrapper
        raise RuntimeError(f"An unexpected error occurred during module loading: {e}") from e

# Example usage structure (not part of the required function, but for context)
# try:
#     handle_version_specific_import("my_specific_module")
# except Exception as e:
#     custom_exception_handler(e)
