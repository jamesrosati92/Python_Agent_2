import os
from google.genai import types
import subprocess

def run_python_file(working_directory, file_path, args=None):
	# Try/except block to handle errors
	try:
		# Check if the file_path is outside the working_directory
		abs_working_dir = os.path.abspath(working_directory)
		abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
		if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

		# Make sure the file_path exists and it points to a regular file
		if not os.path.isfile(abs_file_path):
			return f'Error: "{file_path}" does not exist or is not a regular file'

		# Check that the file name ends with ".py"
		if not abs_file_path.endswith(".py"):
			return f'Error: "{file_path}" is not a Python file'

		# Build the command to run in a subprocess
		command = ["python", abs_file_path]

		# Include any additional args that the user passed
		if args:
			command.extend(args)

		# Run the command using the subprocess function
		result = subprocess.run(
			command,
			cwd=abs_working_dir,
			capture_output=True,
			text=True,
			timeout=30,
		)

		# Build and output string based on "result"
		output = []
		if result.returncode != 0:
			output.append("Process exited with code {result.returncode")
		if not result.stdout and not result.stderr:
			output.append("No output produced")
		output.append(f'STDOUT: {result.stdout}, STDERR: {result.stderr}')

		return output

	except Exception as e:
		return f'Error: executing Python file {e}'

schema_run_python_file = types.FunctionDeclaration(
	name="run_python_file",
	description="Calls a function from another Python file.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
			),
		},
	),
)