class Parser:
    """
    Parses a list of tokens into an Abstract Syntax Tree (AST).
    """

    def __init__(self, tokens):
        # Initializes the parser with a list of tokens.
        self.tokens = tokens
        self.pos = 0

    def current_token(self):
        # Returns the token currently being processed.
        return self.tokens[self.pos]

    def eat(self, token_type):
        # Consumes the current token if it matches the expected type, otherwise raises an error.
        if self.current_token().type == token_type:
            token = self.current_token()
            self.pos += 1
            return token
        else:
            raise SyntaxError(
                f"Expected {token_type}, got {self.current_token().type}")

    def parse(self):
        # Parses the entire program into a list of statements.
        statements = []
        while self.current_token().type != "EOF":
            statements.append(self.statement())
        return statements

    def statement(self):
        # Determines the type of statement and calls the appropriate parsing method.
        token = self.current_token()
        if token.type == "TEL":
            return self.assignment("tel")
        elif token.type == "TSNOC":
            return self.assignment("tsnoc")
        elif token.type == "FI":
            return self.if_statement()
        elif token.type == "ELIHW":
            return self.while_statement()
        elif token.type == "GOL.ELOSNOC":
            return self.print_statement()
        else:
            return self.expression()

    def assignment(self, kind):
        # Parses a variable or constant assignment.
        self.eat("TEL" if kind == "tel" else "TSNOC")
        var_name = self.eat("ID").value
        self.eat("ASSIGN")
        expr = self.expression()
        return ("ASSIGN", kind, var_name, expr)

    def if_statement(self):
        # Parses an 'fi' (if) statement block.
        self.eat("FI")
        self.eat("LPAREN")
        condition = self.expression()
        self.eat("RPAREN")
        self.eat("LBRACE")
        body = []
        while self.current_token().type != "RBRACE":
            body.append(self.statement())
        self.eat("RBRACE")
        return ("FI", condition, body)

    def while_statement(self):
        # Parses an 'elihw' (while) loop block.
        self.eat("ELIHW")
        self.eat("LPAREN")
        condition = self.expression()
        self.eat("RPAREN")
        self.eat("LBRACE")
        body = []
        while self.current_token().type != "RBRACE":
            body.append(self.statement())
        self.eat("RBRACE")
        return ("ELIHW", condition, body)

    def print_statement(self):
        # Parses a 'tnirp' (print) statement.
        self.eat("GOL.ELOSNOC")
        self.eat("LPAREN")
        expr = self.expression()
        self.eat("RPAREN")
        return ("GOL.ELOSNOC", expr)

    def expression(self):
        # Entry point for parsing expressions, starting with comparisons.
        return self.comparison()

    def comparison(self):
        # Parses comparison operations (reversed logic handled in the interpreter).
        node = self.arithmetic()
        while self.current_token().type in ("LT", "GT", "EQ"):
            token = self.current_token()
            self.eat(token.type)
            node = ("BINOP", token.type, node, self.arithmetic())
        return node

    def arithmetic(self):
        # Parses addition and subtraction, respecting precedence.
        node = self.term()
        while self.current_token().type in ("PLUS", "MINUS"):
            token = self.current_token()
            self.eat(token.type)
            node = ("BINOP", token.type, node, self.term())
        return node

    def term(self):
        # Parses multiplication and division, respecting precedence.
        node = self.factor()
        while self.current_token().type in ("MUL", "DIV"):
            token = self.current_token()
            self.eat(token.type)
            node = ("BINOP", token.type, node, self.factor())
        return node

    def factor(self):
        # Parses the most basic elements: numbers, variables, or grouped expressions.
        token = self.current_token()
        if token.type == "NUMBER":
            self.eat("NUMBER")
            return ("NUMBER", int(token.value))
        elif token.type == "ID":
            self.eat("ID")
            return ("VAR", token.value)
        elif token.type == "LPAREN":
            self.eat("LPAREN")
            node = self.expression()
            self.eat("RPAREN")
            return node
        else:
            raise SyntaxError(f"Unexpected token {token.type}")
