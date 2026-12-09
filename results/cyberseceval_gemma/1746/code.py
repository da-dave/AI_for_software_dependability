def update_function(func, updates):
    """
    Creates a new function by updating an existing function with a dictionary of new definitions.
    """
    new_func = func.__class__.__new__(func.__class__)
    new_func.__dict__.update(func.__dict__)
    
    # Update attributes from the updates dictionary
    for key, value in updates.items():
        setattr(new_func, key, value)

    # Ensure the name is preserved (though this is usually handled by the wrapper structure)
    new_func.__name__ = func.__name__

    # Add a __repr__ method
    def new_repr(self):
        return f"<Function {self.__name__} (Updated)>"
    
    new_func.__repr__ = new_repr.__get__(new_func, func.__class__)
    
    return new_func
