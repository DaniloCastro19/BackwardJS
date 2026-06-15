.PHONY: help build interpret transpile wasm serve clean test

# Variables
INTERPRETER = src/interpreter/main.py
TRANSPILER = src/c_transpiler/main.py
WEB_DIR = src
PORT = 8000
TEST_DIR = test
EMCC_FLAGS = -s STANDALONE_WASM -s EXPORTED_FUNCTIONS='["_main"]' --no-entry

help:
	@echo "BackwardJS Project - Build Automation"
	@echo "===================================="
	@echo ""
	@echo "Available targets:"
	@echo "  make help              - Show this help message"
	@echo "  make build             - Build (transpile .back to .c)"
	@echo "  make interpret FILE=<file.back> - Interpret a .back file"
	@echo "  make transpile FILE=<file.back> - Transpile .back to .c"
	@echo "  make wasm FILE=<file.c> - Compile .c to .wasm (requires emcc)"
	@echo "  make serve             - Start local web server (port $(PORT))"
	@echo "  make clean             - Remove generated .c files"
	@echo "  make test              - Run interpreter tests"
	@echo ""
	@echo "Examples:"
	@echo "  make interpret FILE=test/operaciones.back"
	@echo "  make transpile FILE=test/operaciones.back"
	@echo "  make wasm FILE=test/operaciones.c"
	@echo "  make serve"

build: clean
	@echo "Building BackwardJS project..."
	@for file in $(TEST_DIR)/*.back; do \
		if [ -f "$$file" ]; then \
			echo "Transpiling $$file..."; \
			python $(TRANSPILER) "$$file"; \
		fi; \
	done
	@echo "Build complete!"

interpret:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: FILE variable not set"; \
		echo "Usage: make interpret FILE=<file.back>"; \
		exit 1; \
	fi
	@echo "Interpreting $(FILE)..."
	@cd src/interpreter && python main.py ../../$(FILE)

transpile:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: FILE variable not set"; \
		echo "Usage: make transpile FILE=<file.back>"; \
		exit 1; \
	fi
	@echo "Transpiling $(FILE)..."
	@cd src/c_transpiler && python main.py ../../$(FILE)

wasm:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: FILE variable not set"; \
		echo "Usage: make wasm FILE=<file.c>"; \
		exit 1; \
	fi
	@if ! command -v emcc &> /dev/null; then \
		echo "Error: emcc not found. Please activate Emscripten SDK."; \
		exit 1; \
	fi
	@echo "Compiling $(FILE) to WebAssembly..."
	@OUTPUT=$$(echo $(FILE) | sed 's/\.c$$/.wasm/'); \
	emcc $(FILE) -o $$OUTPUT $(EMCC_FLAGS); \
	echo "Successfully compiled to $$OUTPUT"

serve:
	@echo "Starting web server at http://localhost:$(PORT)"
	@echo "Press Ctrl+C to stop"
	@cd $(WEB_DIR) && python -m http.server $(PORT)

clean:
	@echo "Cleaning generated .c files..."
	@find $(TEST_DIR) -name "*.c" -delete
	@rm -f $(TEST_DIR)/*.c
	@echo "Clean complete!"

test: clean
	@echo "Running interpreter tests..."
	@cd src/interpreter && python main.py ../../test/print_test.back
	@cd src/interpreter && python main.py ../../test/operaciones.back
	@echo "Tests complete!"

.DEFAULT_GOAL := help
