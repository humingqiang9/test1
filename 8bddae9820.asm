section .text
    global _start

; Function to add two integers
; Parameters: eax = first number, ebx = second number
; Returns: eax = sum
add_numbers:
    add eax, ebx        ; Add ebx to eax
    ret                 ; Return to caller

_start:
    ; Example usage
    mov eax, 5          ; First number
    mov ebx, 7          ; Second number
    call add_numbers    ; Call our function
    ; Result is now in eax (should be 12)
    
    ; Exit program
    mov ebx, 0          ; Exit code
    mov eax, 1          ; sys_exit
    int 0x80            ; Call kernel