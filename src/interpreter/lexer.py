from token import Token, TOKEN_TYPES
import re

class Lexer:
    """
    Converts raw source code into a list of tokens.
    """

    def __init__(self, text):
        # Initializes the lexer with the input source code.
        self.text = text
        self.pos = 0
        self.tokens = []

    def tokenize(self):
        # Iterates through the source code and matches text against token patterns.
        while self.pos < len(self.text):
            match = None
            for token_type, pattern in TOKEN_TYPES:
                regex = re.compile(pattern)
                match = regex.match(self.text, self.pos)
                if match:
                    value = match.group(0)
                    # Ignore whitespace and comments.
                    if token_type not in ["WHITESPACE", "COMMENT"]:
                        self.tokens.append(Token(token_type, value))
                    self.pos = match.end(0)
                    break
            if not match:
                raise SyntaxError(
                    f"Illegal character at position {self.pos}: {self.text[self.pos]}"
                )
        # Add an End Of File token.
        self.tokens.append(Token("EOF", None))
        return self.tokens
