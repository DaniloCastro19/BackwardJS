
class Interpreter:
    """
    Executes the Abstract Syntax Tree (AST).
    """

    def __init__(self):
        # Initializes the interpreter with empty variable and constant stores.
        self.variables = {}
        self.constants = set()

    def interpret(self, statements):
        # Iterates through and evaluates each statement in the AST.
        result = None
        for stmt in statements:
            result = self.eval(stmt)
        return result

    def eval(self, node):
        # Recursively evaluates nodes in the AST.
        if node[0] == "NUMBER":
            return node[1]

        elif node[0] == "VAR":
            if node[1] in self.variables:
                return self.variables[node[1]]
            raise NameError(f"Undefined variable {node[1]}")

        elif node[0] == "ASSIGN":
            kind, name, expr = node[1], node[2], node[3]
            if name in self.constants:
                raise TypeError(f"Cannot reassign to constant {name}")
            value = self.eval(expr)
            self.variables[name] = value
            if kind == "tsnoc":
                self.constants.add(name)
            return value

        elif node[0] == "BINOP":
            op, left, right = node[1], node[2], node[3]
            l_val = self.eval(left)
            r_val = self.eval(right)
            if op == "PLUS":
                return l_val + r_val
            if op == "MINUS":
                return l_val - r_val
            if op == "MUL":
                return l_val * r_val
            if op == "DIV":
                return l_val // r_val  # Integer division
            if op == "LT":
                return l_val < r_val  # '>' token means '<'
            if op == "GT":
                return l_val > r_val  # '<' token means '>'
            if op == "EQ":
                return l_val == r_val  # '!=' token means '=='

        elif node[0] == "FI":
            condition, body = node[1], node[2]
            if self.eval(condition):
                res = None
                for stmt in body:
                    res = self.eval(stmt)
                return res

        elif node[0] == "ELIHW":
            condition, body = node[1], node[2]
            res = None
            while self.eval(condition):
                for stmt in body:
                    res = self.eval(stmt)
            return res

        elif node[0] == "GOL.ELOSNOC":
            expr = node[1]
            value = self.eval(expr)
            print(value)
            return value
        return None
