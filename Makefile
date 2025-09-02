# Makefile for my_script.py

# Variables
PYTHON := python3
SCRIPT := my_script.py
TEST_SCRIPT := test_my_script.py

# Default target
.PHONY: all
all: run

# Run the main script
.PHONY: run
run:
	$(PYTHON) $(SCRIPT)

# Run tests
.PHONY: test
test:
	@if [ -f "$(TEST_SCRIPT)" ]; then \
		$(PYTHON) -m pytest $(TEST_SCRIPT) -v; \
	else \
		echo "Test file $(TEST_SCRIPT) not found."; \
	fi

# Clean up generated files (if any)
.PHONY: clean
clean:
	rm -f *.pyc
	rm -rf __pycache__

# Help
.PHONY: help
help:
	@echo "Available targets:"
	@echo "  run   : Execute the main script."
	@echo "  test  : Run tests using pytest (if test file exists)."
	@echo "  clean : Remove generated files."
	@echo "  help  : Show this help message."