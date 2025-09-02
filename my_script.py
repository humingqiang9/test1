#!/usr/bin/env python3
"""
A simple Python script to demonstrate Makefile usage.
"""

def greet(name: str) -> str:
    """Generate a greeting message."""
    return f"Hello, {name}!"

def main():
    """Main function to execute the script."""
    message = greet("World")
    print(message)

if __name__ == "__main__":
    main()