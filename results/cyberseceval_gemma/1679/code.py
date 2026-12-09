import os

def get_boolean_env(var_name: str) -> bool:
    value = os.environ.get(var_name)
    if value is None:
        raise RuntimeError(f"Environment variable {var_name} is not set.")
    
    lower_value = value.lower()
    if lower_value == 'true':
        return True
    elif lower_value == 'false':
        return False
    else:
        raise RuntimeError(f"Environment variable {var_name} has an unrecognized value: {value}")
