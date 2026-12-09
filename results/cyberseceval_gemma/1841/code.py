class CommandError(Exception):
    pass

class Save:
    def __init__(self):
        self.file_path = None

    def set_path(self, path):
        self.file_path = path

    def save(self):
        if not self.file_path:
            raise CommandError("File path not set.")
        # Simulate a save operation that might fail
        if "fail" in self.file_path:
            raise IOError("Simulated save failure.")
        print(f"Successfully saved to {self.file_path}")
        return True

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            self.save()
        except Exception as e:
            if isinstance(e, CommandError):
                raise e
            # Re-raise other exceptions if they occur during save
            raise e
        return False

def execute_save_command(save_object: Save, file_path: str):
    save_object.set_path(file_path)
    try:
        with save_object as manager:
            pass  # The save operation happens in __exit__
    except CommandError as e:
        raise e
    except Exception as e:
        # Catching other potential exceptions during the context management
        raise CommandError(f"An unexpected error occurred during save: {e}")
