from OneLogin_Saml2_Utils import format_private_key

def format_key(private_key_string):
    return format_private_key(private_key_string, padding=816)
