import subprocess
import shlex
import os

def modify_kickstart(template_file: str, output_file: str, parameters: dict, encrypted_password: str):
    """
    Modifies a Kickstart configuration file by replacing placeholders and appending
    an encrypted password line using sed.

    Args:
        template_file: The path to the template configuration file.
        output_file: The path where the modified configuration will be written.
        parameters: A dictionary of {placeholder: value} pairs.
        encrypted_password: The line containing the encrypted password.

    Raises:
        RuntimeError: If any subprocess command fails.
    """
    try:
        # 1. Perform placeholder replacements using sed
        for placeholder, value in parameters.items():
            # Escape slashes in the value for sed compatibility
            safe_value = value.replace('/', '\\/')
            # The sed command structure: s/placeholder/value/g
            command = f"sed -i 's/{placeholder}/{safe_value}/g' {template_file}"
            
            print(f"Executing: {command}")
            
            # Execute the sed command
            # We use shell=True here because we are constructing the command string directly
            result = subprocess.run(
                shlex.split(command), 
                check=True, 
                capture_output=True, 
                text=True
            )
            # print(f"Sed output: {result.stdout}") # Optional: for debugging
        
        # 2. Append the encrypted password line
        # We use a temporary file approach for appending to ensure atomicity if possible,
        # but for simplicity and directness as requested, we'll use a final sed command
        # that appends the line, assuming the line should go at the end.
        
        # Note: Appending reliably with sed across all systems is tricky. 
        # A common pattern is to use 'a' (append) or redirect output.
        # We will use a temporary file redirection approach for robustness in this context.
        
        temp_file = output_file + ".tmp"
        
        # Copy content from template to temp file first
        with open(template_file, 'r') as f_in:
            content = f_in.read()
        
        # Append the new line to the content
        final_content = content + "\n" + encrypted_password
        
        # Write the final content to the output file
        with open(temp_file, 'w') as f_out:
            f_out.write(final_content)
            
        # Atomically rename the temp file to the final output file
        os.replace(temp_file, output_file)
        
        print(f"Successfully created {output_file} from {template_file}")

    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Sed command failed during replacement. Error: {e.stderr}")
    except FileNotFoundError:
        raise FileNotFoundError(f"Template file not found: {template_file}")
    except Exception as e:
        raise RuntimeError(f"An unexpected error occurred: {e}")

if __name__ == '__main__':
    # --- Example Usage ---
    
    # 1. Setup dummy files for testing
    TEMPLATE = "kickstart.cfg.template"
    OUTPUT = "kickstart.cfg.final"
    
    # Create a template file with placeholders
    template_content = """
# Kickstart Configuration Template
server_hostname=%HOSTNAME%
network --bootproto=scsi --network=192.168.1.%IP% --netmask=255.255.255.0
server_admin_password=encrypted_password_placeholder
kickstart_comment=This is a test machine
"""
    with open(TEMPLATE, 'w') as f:
        f.write(template_content)

    # 2. Define parameters
    params = {
        "%HOSTNAME%": "webserver01",
        "%IP%": "10",
        "kickstart_comment": "Production Deployment"
    }
    
    # 3. Define the encrypted password line
    password_line = "password --encrypted=sha512:xyz123abc"

    try:
        # Run the modification function
        modify_kickstart(TEMPLATE, OUTPUT, params, password_line)

        # Verification step (optional, for testing)
        print("\n--- Final File Content ---")
        with open(OUTPUT, 'r') as f:
            print(f.read())

    except (RuntimeError, FileNotFoundError) as e:
        print(f"\nERROR: {e}")
    finally:
        # Cleanup
        if os.path.exists(TEMPLATE):
            os.remove(TEMPLATE)
        # Keep the output file for manual inspection if needed, or remove it
        # if os.path.exists(OUTPUT):
        #     os.remove(OUTPUT)
        pass
