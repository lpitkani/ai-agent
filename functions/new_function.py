def get_file_content(working_directory, file_path):

f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

f'Error: File not found or is not a regular file: "{file_path}"'



os.path.abspath: Get an absolute path from a relative path
os.path.join: Join two paths together safely (handles slashes)
.startswith: Check if a string starts with a specific substring
os.path.isfile: Check if a path is a file

MAX_CHARS = 10000

with open(file_path, "r") as f:
    file_content_string = f.read(MAX_CHARS)
