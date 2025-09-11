; x86 Assembly function to add two numbers
; Function: add_numbers
; Parameters: eax = first number, ebx = second number
; Returns: eax = sum of the two numbers

section .text
global add_numbers

add_numbers:
    ; Add ebx to eax
    add eax, ebx
    
    ; Return result in eax
    ret