# Makefile for running and testing a Python script

# Variables
PYTHON = python3
SCRIPT = sample_script.py
TEST = test_sample_script.py

# Default target
.PHONY: help
help:
	@echo "Available commands:"
	@echo "  make run     - Run the Python script"
	@echo "  make test    - Run the unit tests"
	@echo "  make clean   - Clean up Python cache files"

# Run the Python script
.PHONY: run
run:
	$(PYTHON) $(SCRIPT)

# Run the unit tests
.PHONY: test
test:
	$(PYTHON) -m unittest $(TEST) -v

# Clean up Python cache files
.PHONY: clean
clean:
	rm -rf __pycache__/
	rm -rf *.pyc