# Makefile for running and testing my_script.py

# Default target
.PHONY: all
all: run

# Run the Python script
.PHONY: run
run:
	python3 my_script.py

# Run the tests
.PHONY: test
test:
	python3 -m unittest test_my_script.py -v

# Help message
.PHONY: help
help:
	@echo "Available targets:"
	@echo "  run   - Execute the Python script"
	@echo "  test  - Run the unit tests"
	@echo "  all   - Run the script (default target)"
	@echo "  help  - Show this help message"