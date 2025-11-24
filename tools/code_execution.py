import sys
import io
import contextlib

def execute_python_code(code: str) -> str:
    """
    Executes Python code and returns the output.
    Useful for complex calculations, simulations (Monte Carlo), or data analysis.
    
    Args:
        code: The Python code to execute.
    """
    # Create a string buffer to capture stdout
    output_buffer = io.StringIO()
    
    try:
        # Redirect stdout to the buffer
        with contextlib.redirect_stdout(output_buffer):
            # Execute the code in a restricted global namespace (optional safety)
            # For this prototype, we allow standard imports needed for finance
            exec_globals = {}
            exec(code, exec_globals)
            
        # Get the output
        result = output_buffer.getvalue()
        
        # If no output, check if the last expression has a value (REPL style)
        if not result:
            return "Code executed successfully (No output)."
            
        return result
        
    except Exception as e:
        return f"Error executing code: {str(e)}"
