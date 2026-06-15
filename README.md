# BackwardJS Build Automation

This project uses a Makefile-based build system with a Windows batch wrapper for cross-platform support.

## Quick Start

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

## Available Targets

| Target | Command | Purpose |
|--------|---------|---------|
| `help` | `make help` | Show all commands |
| `build` | `make build` | Transpile all `.back` to `.c` |
| `interpret` | `make interpret FILE=<file.back>` | Run interpreter on file |
| `transpile` | `make transpile FILE=<file.back>` | Convert `.back` to `.c` |
| `serve` | `make serve` | Start web server (port 8000) |
| `clean` | `make clean` | Remove generated `.c` files |
| `test` | `make test` | Run all tests |

## Features Automated

✅ **Build** - Transpile BackwardJS to C with dead code elimination
✅ **Interpretation** - Execute BackwardJS programs with metrics
✅ **Transpilation** - Convert code to C with optimizations
✅ **Web Server** - Local development server for `index.html`

## Examples

```bash
# Interpret a test file and see execution time
make interpret FILE=src/test/operaciones.back

# Transpile a file to C
make transpile FILE=src/test/operaciones.back

# Build all test files
make build

# Run complete test suite
make test

# Start web server
make serve
# Then open http://localhost:8000
```

