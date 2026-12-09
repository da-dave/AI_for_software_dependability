import importlib.util
import sys

def execute_file_as_module(file_path):
    """
    Reads a file, executes the code in the file, and sets the module name and 
    file path as attributes of the module.
    """
    module_name = file_path.replace('/', '.').replace('\\', '.')[:-3] # Simple heuristic for module name
    
    # Create a module object
    module = sys.modules.setdefault(module_name, None)
    
    # Load the module from the file
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None:
        raise FileNotFoundError(f"Could not find spec for file: {file_path}")
        
    module_obj = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module_obj
    
    try:
        spec.loader.exec_module(module_obj)
    except Exception as e:
        print(f"Error executing code in {file_path}: {e}")
        return None

    # Set attributes on the loaded module object
    module_obj.file_path = file_path
    module_obj.module_name = module_name
    
    return module_obj
