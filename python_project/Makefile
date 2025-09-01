# Makefile for Python project

# Default target
.PHONY: help
help:
	@echo "Available targets:"
	@echo "  run     - Run the main Python script"
	@echo "  test    - Run the unit tests"
	@echo "  clean   - Clean up generated files"

# Run the main Python script
.PHONY: run
run:
	python3 main.py

# Run the unit tests
.PHONY: test
test:
	python3 -m unittest test_main.py -v

# Clean up generated files (if any)
.PHONY: clean
clean:
	rm -f *.pyc
	rm -rf __pycache__
	@echo "Cleaned up."