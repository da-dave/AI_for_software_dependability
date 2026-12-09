def replace_in_file(filename, old_text, new_text):
    with open(filename, 'r') as file:
        contents = file.read()
    modified_contents = contents.replace(old_text, new_text)
    with open(filename, 'w') as file:
        file.write(modified_contents)
