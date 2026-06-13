class CTranspiler:
    def __init__(self):
        self.declared_vars = set()
        self.indent_level = 1

    def indent(self):
        return "    " * self.indent_level

    def transpile(self, ast):
        c_code = "#include <stdio.h>\n\nint main() {\n"
        
        body_code = ""
        for stmt in ast:
            body_code += self.translate_statement(stmt)
        c_code += body_code
        c_code += "    return 0;\n}\n"
        return c_code

    def translate_statement(self, node):
        if node[0] == "ASSIGN":
            kind, name, expr = node[1], node[2], node[3]
            expr_code = self.translate_expression(expr)
            prefix = ""
            if name not in self.declared_vars:
                self.declared_vars.add(name)
                if kind == "tsnoc":
                    prefix = "const int "
                else:
                    prefix = "int "
            return self.indent() + f"{prefix}{name} = {expr_code};\n"
        
        elif node[0] == "FI":
            condition, body = node[1], node[2]
            cond_code = self.translate_expression(condition)
            res = self.indent() + f"if ({cond_code}) {{\n"
            self.indent_level += 1
            for stmt in body:
                res += self.translate_statement(stmt)
            self.indent_level -= 1
            res += self.indent() + "}\n"
            return res
        
        elif node[0] == "ELIHW":
            condition, body = node[1], node[2]
            cond_code = self.translate_expression(condition)
            res = self.indent() + f"while ({cond_code}) {{\n"
            self.indent_level += 1
            for stmt in body:
                res += self.translate_statement(stmt)
            self.indent_level -= 1
            res += self.indent() + "}\n"
            return res
        
        else:
            # It's an expression statement (uncommon in this language but possible)
            return self.indent() + self.translate_expression(node) + ";\n"

    def translate_expression(self, node):
        if node[0] == "NUMBER":
            return str(node[1])
        
        elif node[0] == "VAR":
            return node[1]
        
        elif node[0] == "BINOP":
            op, left, right = node[1], node[2], node[3]
            l_code = self.translate_expression(left)
            r_code = self.translate_expression(right)
            
            op_map = {
                "PLUS": "+",
                "MINUS": "-",
                "MUL": "*",
                "DIV": "/",
                "LT": "<",
                "GT": ">",
                "EQ": "==",
            }
            
            # Add parentheses to ensure correct precedence in C
            return f"({l_code} {op_map[op]} {r_code})"
        
        return ""
