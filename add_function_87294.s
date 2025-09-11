# Assembly function to add two integers
# Uses x86-64 assembly syntax (AT&T)

.text
.globl add_numbers

# Function: add_numbers
# Parameters: %rdi (first number), %rsi (second number)
# Returns: sum in %rax
add_numbers:
    movq %rdi, %rax    # Move first parameter to return register
    addq %rsi, %rax    # Add second parameter to the result
    ret                # Return (result is in %rax)