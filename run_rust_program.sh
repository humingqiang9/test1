#!/bin/bash
# This script demonstrates how to compile and run the Rust program
# It assumes you have Rust installed on your system

echo "Compiling the Rust program..."
rustc hello_rust_program.rs -o hello_rust_program

echo "Running the compiled program..."
./hello_rust_program