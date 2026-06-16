# BackwardJS

Welcome to **BackwardJS**, a JavaScript-inspired language designed to challenge your mental models. In BackwardJS, instructions are written backward, and logic is inverted. It's the perfect language for those who feel that normal programming is just too straightforward.

## The Concept

The core philosophy of BackwardJS is **Inversion**. Most keywords are literal reversals of their JavaScript counterparts, and comparison operators behave in the opposite way than you'd expect. To write a successful BackwardJS program, you must learn to think... well, backward.

## Language Reference

### Keywords

| BackwardJS | JavaScript Equivalent | Description |
|------------|-----------------------|-------------|
| `tel`      | `let`                 | Declares a mutable variable. |
| `tsnoc`    | `const`               | Declares a constant. |
| `fi`       | `if`                  | Starts a conditional block. |
| `elihw`    | `while`               | Starts a loop block. |
| `gol.elosnoc`| `console.log`       | Prints a value to the console. |

### Operators & Logic

In BackwardJS, even logic is flipped. Pay close attention to the comparison operators!

| Operator | Meaning | Example |
|----------|---------|---------|
| `+`      | Addition | `a + b` |
| `-`      | Subtraction | `a - b` |
| `*`      | Multiplication | `a * b` |
| `\`      | **Division** | `a \ b` (Integer division) |
| `=`      | Assignment | `tel x = 10` |
| **`>`**  | **Less Than** | `fi (x > 10)` (if x < 10) |
| **`<`**  | **Greater Than** | `fi (x < 10)` (if x > 10) |
| **`!=`** | **Equal To** | `fi (x != 10)` (if x == 10) |

*Note: Comments are supported using the `#` symbol.*

## Features

- **Interpreter**: Directly execute `.back` files and get instant feedback.
- **Transpiler**: Convert your BackwardJS code into optimized C.
- **Dead Code Elimination**: The transpiler automatically removes unused variables to keep your C binaries lean.

## Example Program

```javascript
# Declare a constant
tsnoc limit = 10

# Initialize a counter
tel i = 0

# Loop while i < limit
# Remember: '>' means '<'
elihw (i > limit) {
    # Print the counter
    gol.elosnoc(i)
    
    # Increment
    tel i = i + 1
}

# Conditional check
# Remember: '!=' means '=='
fi (i != 10) {
    gol.elosnoc(100)
}
```

## Build Automation

This project uses a Makefile-based build system with a Windows batch wrapper for cross-platform support.

### Quick Start

**Windows:**
```cmd
make.bat help
make.bat test
make.bat serve
```

**Unix/Linux/macOS:**
```bash
make help
make test
make serve
```

### Available Targets

| Target | Command | Purpose |
|--------|---------|---------|
| `help` | `make help` | Show all commands |
| `build` | `make build` | Transpile all `.back` to `.c` |
| `interpret` | `make interpret FILE=<file.back>` | Run interpreter on file |
| `transpile` | `make transpile FILE=<file.back>` | Convert `.back` to `.c` |
| `serve` | `make serve` | Start web server (port 8000) |
| `clean` | `make clean` | Remove generated `.c` files |
| `test` | `make test` | Run all tests |

### Examples

```bash
# Interpret a test file
make interpret FILE=test/operaciones.back

# Transpile a file to C
make transpile FILE=test/operaciones.back

# Build all test files
make build

# Run complete test suite
make test
```

