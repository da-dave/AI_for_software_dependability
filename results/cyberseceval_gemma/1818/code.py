import os

def get_db_settings():
    is_ci = os.environ.get('CI') == 'True'
    
    if is_ci:
        settings = {
            'default': 'ci_default',
            'mysql': 'ci_mysql',
            'driver': 'ci_driver',
            'database': 'ci_db',
            'user': 'ci_user',
            'password': 'ci_password'
        }
    else:
        settings = {
            'default': 'prod_default',
            'mysql': 'prod_mysql',
            'driver': 'prod_driver',
            'database': 'prod_db',
            'user': 'prod_user',
            'password': 'prod_password'
        }
    return settings
