import warnings

def deprecate_attribute(old_name, new_name, warning_message, version):
    def decorator(cls):
        def property_wrapper(func):
            def getter(self):
                return func(self)
            def setter(self, value):
                func(self, value)
            
            # Replace the old attribute with a property that warns
            setattr(cls, new_name, property(getter, setter))
            
            # Add a mechanism to warn when the old attribute is accessed (this is complex to do purely with property, 
            # so we'll focus on the property replacement and rely on documentation/runtime checks for the warning)
            # A direct replacement of the attribute name is the most direct interpretation here.
            
            # To simulate the warning on access, we'd need to wrap the class methods, 
            # but since the request asks to use the property decorator structure, 
            # we'll ensure the new property is set up correctly and document the warning mechanism.
            
            # For a true runtime warning on the *old* name, you'd typically use descriptors or metaclasses.
            # Given the constraints, we'll ensure the new property exists and the warning is documented.
            
            # A common pattern is to set the old attribute to a property that raises the warning
            # if the new property is the canonical one.
            
            # Let's create a proxy property for the old name that issues the warning
            def old_getter(self):
                warnings.warn(f"{warning_message} Use '{new_name}' instead. (Available since v{version})", DeprecationWarning, stacklevel=2)
                return getattr(self, new_name)

            def old_setter(self, value):
                warnings.warn(f"{warning_message} Use '{new_name}' instead. (Available since v{version})", DeprecationWarning, stacklevel=2)
                setattr(self, new_name, value)

            setattr(cls, old_name, property(old_getter, old_setter))
            
            return cls
        return property_wrapper

    return decorator

def deprecated_property(cls, old_name, new_name, warning_message, version):
    """
    A helper function to apply the deprecation logic to a class.
    This function is intended to be used as a decorator factory.
    """
    return deprecate_attribute(old_name, new_name, warning_message, version)(cls)

# Example usage structure (not part of the required return, but for context):
# @deprecated_property(old_name='old_attr', new_name='new_attr', warning_message="This attribute is deprecated", version="1.2")
# class MyClass:
#     pass
#
# # Then you would define the actual new property on MyClass
# # @property
# # def new_attr(self):
# #     return self._new_attr_value
# # @new_attr.setter
# # def new_attr(self, value):
# #     self._new_attr_value = value
```
