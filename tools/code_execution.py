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
        if not result or result.strip() == "":
            return "Code executed but produced no output. Please ensure your code includes print() statements to display results."
            
        return result
        
    except Exception as e:
        error_msg = f"Error executing code: {str(e)}\n\n"
        error_msg += "FALLBACK: Using rule-of-thumb estimation:\n"
        error_msg += "- At 10% annual return, investments roughly double every 7 years\n"
        error_msg += "- For SIP: Monthly investment × 12 months × Years × (1 + CAGR/2) gives approximate value\n"
        error_msg += "- Example: ₹5,000/month for 10 years ≈ ₹10-11 lakhs at 10% return\n"
        return error_msg
