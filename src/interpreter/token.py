class Token:
    """
    Represents a single token in the backwardJS language.
    """

    def __init__(self, type, value):
        # Initializes a token with a specific type and value.
        self.type = type
        self.value = value

    def __repr__(self):
        # Returns a string representation of the token for debugging.
        return f"Token({self.type}, {self.value})"


# Define the token types and their corresponding regular expressions.
# Note the reversed logic for certain operators and keywords.
TOKEN_TYPES = [
    ("TSNOC", r"tsnoc"),  # Reversed 'const'
    ("TEL", r"tel"),  # Reversed 'let'
    ("FI", r"fi"),  # Reversed 'if'
    ("ELIHW", r"elihw"),  # Reversed 'while'
    ("GOL.ELOSNOC", r"gol.elosnoc"),  # Reversed 'print'
    ("NUMBER", r"\d+"),
    ("ID", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("PLUS", r"\+"),
    ("MINUS", r"-"),
    ("MUL", r"\*"),
    ("DIV", r"\\"),  # '\' used for division
    ("LT", r">"),  # Reversed: '>' means '<'
    ("GT", r"<"),  # Reversed: '<' means '>'
    ("EQ", r"!="),  # Reversed: '!=' means '=='
    ("ASSIGN", r"="),
    ("LPAREN", r"\("),
    ("RPAREN", r"\)"),
    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),
    ("WHITESPACE", r"\s+"),
    ("COMMENT", r"#.*"),
]
