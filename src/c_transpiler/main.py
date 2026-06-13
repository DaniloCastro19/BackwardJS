import sys
import os
import time
from transpiler import CTranspiler

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "interpreter")))

from lexer import Lexer
from parser import Parser

def main():
    start_time = time.perf_counter()
    
    if len(sys.argv) < 2:
        print("Usage: python main.py <filename.back> [output.c]")
        return

    filename = sys.argv[1]
    if not filename.endswith(".back"):
        print("Error: Only .back files are supported.")
        return

    output_filename = sys.argv[2] if len(sys.argv) > 2 else filename.replace(".back", ".c")

    try:
        with open(filename, "r") as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
        return

    lexer = Lexer(code)
    try:
        tokens = lexer.tokenize()
    except SyntaxError as e:
        print(f"Lexer Error: {e}")
        return

    parser = Parser(tokens)
    try:
        ast = parser.parse()
    except SyntaxError as e:
        print(f"Parser Error: {e}")
        return

    transpiler = CTranspiler()
    c_code = transpiler.transpile(ast)

    with open(output_filename, "w") as f:
        f.write(c_code)

    end_time = time.perf_counter()
    elapsed_time = (end_time - start_time) * 1000
    print(f"Successfully transpiled {filename} to {output_filename}")
    print(f"Transpilation time: {elapsed_time:.2f}ms")

if __name__ == "__main__":
    main()
