import subprocess
import tkinter as tk
from tkinter import scrolledtext

def run_pylint_gui(module_name):
    root = tk.Tk()
    root.title(f"Pylint Report for {module_name}")

    # Configure the main window appearance
    root.geometry("800x600")
    root.configure(bg='#f0f0f0')

    # Text area for displaying results
    text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=30, font=("Consolas", 10))
    text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    # Status bar
    status_label = tk.Label(root, text="Running Pylint...", bd=1, relief=tk.SUNKEN, anchor=tk.W)
    status_label.pack(side=tk.BOTTOM, fill=tk.X)

    def update_status(message):
        status_label.config(text=message)
        root.update_idletasks()

    def display_result(line, level):
        """Inserts a colored line into the text widget."""
        text_area.config(state=tk.NORMAL)
        
        # Determine color based on level (simplified mapping)
        if level == 'ERROR':
            tag = 'error'
            color = 'red'
        elif level == 'WARNING':
            tag = 'warning'
            color = 'orange'
        elif level == 'convention':
            tag = 'convention'
            color = 'blue'
        else:
            tag = 'info'
            color = 'black'

        # Configure tags for colors
        text_area.tag_config(tag, foreground=color)
        
        # Insert the line
        text_area.insert(tk.END, f"[{level.upper()}] {line}\n")
        text_area.tag_add(tag, text_area.index(tk.END + '-1c'), tk.END)
        
        text_area.see(tk.END) # Auto-scroll
        text_area.config(state=tk.DISABLED) # Keep read-only

    def run_pylint():
        update_status("Pylint is running. Please wait...")
        root.update_idletasks()

        try:
            # Run pylint. We capture stdout/stderr which contains the report.
            # We use subprocess.run to get the full output.
            result = subprocess.run(
                ['pylint', module_name],
                capture_output=True,
                text=True,
                check=False, # Do not raise exception on non-zero exit code
                encoding='utf-8'
            )

            # Clear previous content
            text_area.config(state=tk.NORMAL)
            text_area.delete('1.0', tk.END)
            text_area.config(state=tk.DISABLED)

            # Process the output line by line
            output = result.stdout + result.stderr
            
            # Simple parsing: Pylint output usually follows a pattern like:
            # file:line:col: message (symbol)
            # We will iterate over lines and try to categorize them based on content.
            
            lines = output.splitlines()
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # Heuristic parsing for common Pylint formats (e.g., C0103: line 10:
                # or just the summary lines)
                
                level = 'info'
                if 'error' in line.lower() or 'E' in line:
                    level = 'ERROR'
                elif 'warning' in line.lower() or 'W' in line:
                    level = 'WARNING'
                elif 'convention' in line.lower() or 'C' in line:
                    level = 'convention'
                
                # For simplicity, we display the raw line with the inferred level
                display_result(line, level)

            # Final status update
            if result.returncode == 0:
                update_status(f"Pylint finished successfully for {module_name}.")
            else:
                update_status(f"Pylint finished with errors/warnings for {module_name}. Check output.")

        except FileNotFoundError:
            error_msg = "Error: 'pylint' command not found. Please ensure Pylint is installed and in your PATH."
            text_area.config(state=tk.NORMAL)
            text_area.insert(tk.END, f"FATAL ERROR:\n{error_msg}\n")
            text_area.config(state=tk.DISABLED)
            update_status("Error during execution.")
        except Exception as e:
            error_msg = f"An unexpected error occurred: {e}"
            text_area.config(state=tk.NORMAL)
            text_area.insert(tk.END, f"FATAL ERROR:\n{error_msg}\n")
            text_area.config(state=tk.DISABLED)
            update_status("Critical error.")

        # Disable the GUI after processing is complete
        root.after(100, root.quit)


    # Start the process in a way that keeps the GUI responsive (though subprocess is blocking)
    # We run the main logic in a thread in a real app, but for this simple example, 
    # we just start the process and let the GUI wait for the result.
    
    # To prevent the GUI from freezing completely during the subprocess call, 
    # we would typically use threading. However, for a direct function call requirement, 
    # we execute the blocking call and rely on the update_status calls to keep the UI alive briefly.
    
    # Since Tkinter mainloop is running, we must run the blocking call in a separate thread 
    # to prevent the GUI from freezing.
    import threading
    
    thread = threading.Thread(target=run_pylint)
    thread.start()

    root.mainloop()

if __name__ == '__main__':
    # Example usage: You must have a file named 'my_module.py' in the same directory
    # or change this to a valid path.
    # To test, create a file named 'test_module.py' with some intentional errors.
    run_pylint_gui('test_module.py')
