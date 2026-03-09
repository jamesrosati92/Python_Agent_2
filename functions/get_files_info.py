import os
from google.genai import types

def get_files_info(working_directory, directory="."):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		#gets the path to working_directory

		target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
		#combines and formats the paths

		#check if target_dir falls within absolute working_dir path
		if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
		
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

		# Check is the passed parameter 'directory' is actually a directory
		if not os.path.isdir(target_dir):
			return f'Error: "{directory}" is not a directory'

		# Record the name, file size of each item in the directory, noting if the item is a directory, too.
		dir_list = []
		for item in os.listdir(target_dir):
			filepath = os.path.join(target_dir, item)
			is_dir = os.path.isdir(filepath)
			file_size = os.path.getsize(filepath)
			item_meta = f'{item}: file_size={file_size} bytes, is_dir={is_dir}'
			dir_list.append(item_meta)
		return "\n".join(dir_list)

	except Exception as e:
		return f"Error listing files: {e}"


schema_get_files_info = types.FunctionDeclaration(
	name="get_files_info",
	description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"directory": types.Schema(
				type=types.Type.STRING,
				description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
			),
		},
	),
)