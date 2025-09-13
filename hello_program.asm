; Hello World in x86 Assembly
; This program prints "Hello" to the console

section .data
    hello db 'Hello', 0xA, 0  ; 0xA is newline, 0 is null terminator

section .text
    global _start

_start:
    ; write system call
    mov eax, 4        ; sys_write
    mov ebx, 1        ; stdout
    mov ecx, hello    ; message
    mov edx, 6        ; message length
    int 0x80          ; call kernel

    ; exit system call
    mov eax, 1        ; sys_exit
    mov ebx, 0        ; status
    int 0x80          ; call kernel