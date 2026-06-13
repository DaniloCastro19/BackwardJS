class CTranspiler:
    def __init__(self):
        self.declared_vars = set()
        self.indent_level = 1
        self.var_usage = {}

    def indent(self):
        return "    " * self.indent_level

    def collect_usage(self, ast):
        for stmt in ast:
            self._collect_usage_stmt(stmt)

    def _collect_usage_stmt(self, stmt):
        if stmt[0] == "ASSIGN":
            self._collect_usage_expr(stmt[3])
        elif stmt[0] == "FI":
            self._collect_usage_expr(stmt[1])
            for s in stmt[2]:
                self._collect_usage_stmt(s)
        elif stmt[0] == "ELIHW":
            self._collect_usage_expr(stmt[1])
            for s in stmt[2]:
                self._collect_usage_stmt(s)
        elif stmt[0] == "GOL.ELOSNOC":
            self._collect_usage_expr(stmt[1])
        else:
            self._collect_usage_expr(stmt)

    def _collect_usage_expr(self, expr):
        if expr[0] == "VAR":
            self.var_usage[expr[1]] = self.var_usage.get(expr[1], 0) + 1
        elif expr[0] == "BINOP":
            self._collect_usage_expr(expr[2])
            self._collect_usage_expr(expr[3])

    def transpile(self, ast):
        self.collect_usage(ast)

        c_code = "#include <stdio.h>\n\nint main() {\n"

        body_code = ""
        for stmt in ast:
            code = self.translate_statement(stmt)
            if code is not None:
                body_code += code

        c_code += body_code
        c_code += "    return 0;\n}\n"
        return c_code

    def translate_statement(self, node):
        if node[0] == "ASSIGN":
            kind, name, expr = node[1], node[2], node[3]

            if self.var_usage.get(name, 0) == 0:
                return None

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
                code = self.translate_statement(stmt)
                if code is not None:
                    res += code
            self.indent_level -= 1
            res += self.indent() + "}\n"
            return res

        elif node[0] == "ELIHW":
            condition, body = node[1], node[2]
            cond_code = self.translate_expression(condition)
            res = self.indent() + f"while ({cond_code}) {{\n"
            self.indent_level += 1
            for stmt in body:
                code = self.translate_statement(stmt)
                if code is not None:
                    res += code
            self.indent_level -= 1
            res += self.indent() + "}\n"
            return res

        elif node[0] == "GOL.ELOSNOC":
            expr = node[1]
            expr_code = self.translate_expression(expr)
            return self.indent() + f"printf(\"%d\\n\", {expr_code});\n"

        else:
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

            return f"({l_code} {op_map[op]} {r_code})"

        return ""
