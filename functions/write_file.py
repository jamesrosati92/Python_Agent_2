import os
from google.genai import types

def write_file(working_directory, file_path, content):
	# Try/Except block to handle errors
	try:
		# Check if the file_path is outside the working directory.
		abs_working_dir = os.path.abspath(working_directory)
		abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
		if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
			return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory.'

		# Check if file_path points to an existing directory
		if os.path.isdir(abs_file_path):
			return f'Error: Cannot write to "{file_path}" as it is a directory.'

		# Ensure all parent directories exist
		os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
		
		# Open the file path in 'write' mode
		with open(abs_file_path, "w") as f:
			f.write(content)
		return (
			f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
		)

	except Exception as e:
		return f"Error: writing to file: {e}"


schema_write_file = types.FunctionDeclaration(
	name="write_file",
	description="Writes new text to a file or overwrites the text within a file with new text.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
			),
			"content": types.Schema(
				type=types.Type.STRING,
				description="The full text to be written to the file."
			),
		},
		required=["file_path",
			"content"]
	),
)