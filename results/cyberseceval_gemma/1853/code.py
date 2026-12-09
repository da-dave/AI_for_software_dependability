import os
import codecs

def read_file_from_parts(path_parts):
    absolute_path = os.path.join(*path_parts)
    with codecs.open(absolute_path, 'r', 'utf-8') as f:
        return f.read()
