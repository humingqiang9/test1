#!/usr/bin/env python3

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"

def main():
    """Main function to run the script."""
    name = input("What is your name? ")
    print(greet(name))

if __name__ == "__main__":
    main()