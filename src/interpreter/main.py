from lexer import Lexer
from parser import Parser
from interpreter import Interpreter
import sys


def main():
    """
    The main entry point for the backwardJS interpreter.
    """
    # Check for correct CLI usage.
    if len(sys.argv) < 2:
        print("Usage: python backward_interpreter.py <filename.back>")
        return

    filename = sys.argv[1]
    # Enforce the .back file extension.
    if not filename.endswith(".back"):
        print("Error: Only .back files are supported.")
        return

    # Attempt to read the source file.
    try:
        with open(filename, "r") as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
        return

    # Tokenize the input code.
    lexer = Lexer(code)
    try:
        tokens = lexer.tokenize()
    except SyntaxError as e:
        print(f"Lexer Error: {e}")
        return

    # Parse tokens into an AST.
    parser = Parser(tokens)
    try:
        ast = parser.parse()
    except SyntaxError as e:
        print(f"Parser Error: {e}")
        return

    # Execute the program using the interpreter.
    interpreter = Interpreter()
    try:
        interpreter.interpret(ast)
        # Display variables for verification if any exist.
        if interpreter.variables:
            print("Variables:")
            for var, val in interpreter.variables.items():
                print(f"  {var} = {val}")
    except Exception as e:
        print(f"Runtime Error: {e}")


if __name__ == "__main__":
    # Execute the main function.
    main()
