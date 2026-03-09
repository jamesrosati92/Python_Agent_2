import os
from google.genai import types
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
	try:
		# Get the absolute path of the working directory
		working_dir_abs = os.path.abspath(working_directory)

		# Join and normalise to get the path of the target files
		abs_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

		# Check if file_path is within the working directory
		if os.path.commonpath([working_dir_abs, abs_file_path]) != working_dir_abs:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

		# Check if file_path is a file
		if not os.path.isfile(abs_file_path):
			return f'Error: File not found or is not a regular file: "{file_path}"'

		# Read the file and return its contents as a string
		# Limit the output to 10,000 characters (import this from config.py)
		with open(abs_file_path, "r") as f:
			content = f.read(MAX_CHARS)
			if f.read(1):
				content += (
					f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
				)
		return content
	except Exception as e:
		return f'Error reading file "{file_path}": {e}'

schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
	description="Prints the content of a file, up to a limited number of characters.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="Directory path to list files from, relative to the working directory (default is the working directory itself}",
			),
		},
	),
)