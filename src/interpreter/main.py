from lexer import Lexer
from parser import Parser
from interpreter import Interpreter
import sys
import time


def main():
    """
    The main entry point for the backwardJS interpreter.
    """
    start_time = time.perf_counter()
    
    # Check for correct CLI usage.
    if len(sys.argv) < 2:
        print("Usage: python backward_interpreter.py <filename.back>")
        return

    filename = sys.argv[1]
    debug_mode = "--debug" in sys.argv
    # Enforce the .back file extension.
    if not filename.endswith(".back"):
        print("Error: Only .back files are supported.")
        return

    try:
        with open(filename, "r") as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
        return

    # Tokenization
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
        end_time = time.perf_counter()
        elapsed_ms = (end_time - start_time) * 1000
        if interpreter.variables and debug_mode:
            print("Debug Variables:")
            for var, val in interpreter.variables.items():
                print(f"  {var} = {val}")
        print(f"Execution time: {elapsed_ms:.2f}ms")
    except Exception as e:
        print(f"Runtime Error: {e}")


if __name__ == "__main__":
    main()
