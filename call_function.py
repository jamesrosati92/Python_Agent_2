from google.genai import types
from functions.get_file_content import schema_get_file_content
from functions.get_file_content import get_file_content
from functions.get_files_info import schema_get_files_info
from functions.get_files_info import get_files_info
from functions.run_python_file import schema_run_python_file
from functions.run_python_file import run_python_file
from functions.write_file import schema_write_file
from functions.write_file import write_file

available_functions = types.Tool(
	function_declarations=[
		schema_get_file_content,
		schema_get_files_info,
		schema_run_python_file,
		schema_write_file,
	],
)


# This function will handle the task of calling other functions.

def call_function(function_call, verbose=False):

	# The function_call paremeter is a types.FunctionCall object
	if verbose:
		print(f'Calling function: {function_call.name}({function_call.args})')
	else:
		print(f' - Calling function: {function_call.name}')

	# Map the function names to the actual functions
	# This is a dictionary of names (keys) and funtions (values)
	function_map = {
		'get_file_content': get_file_content,
		'get_files_info': get_files_info,
		'run_python_file': run_python_file,
		'write_file': write_file
	}

	# Check that the function name is not None by assigning it to a variable
	function_name = function_call.name or ""

	# If the provided function name is not in function_map,
	# return a types.Content object that explains the error
	if not function_name in function_map:
		return types.content(
			role="tool",
			parts=[
				types.Part.from_function_response(
					name=function_name,
					response={"error": f"Unknown function: {function_name}"},
			)
		],
	)

	# Handle the arguments from the provided function
	# If function_call.args is None, the dictionary will be empty
	args = dict(function_call.args) if function_call.args else {}
	args["working_directory"] = "./calculator"

	# The values in the function map are callable
	# Save the function's result to a variable
	function_result = function_map[function_name](**args)

	# Return the types.Content with a from_function_response part
	# that describes the output
	return types.Content(
		role="tool",
		parts=[
			types.Part.from_function_response(
				name=function_name,
				response={"result": function_result},
			)
		],
	)