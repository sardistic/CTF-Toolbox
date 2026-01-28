#!/usr/bin/env python3
"""
Analyze the orb binary for exploit development
"""
from pwn import *
import os

# Set context
context.arch = 'amd64'
context.log_level = 'info'

# Path to binary
binary_path = r"C:\Users\User\Downloads\pwn_orb (1)\challenge\orb"

print("=" * 60)
print("Orb Binary Analysis")
print("=" * 60)

# Load binary
try:
    elf = ELF(binary_path)
    print(f"\n[+] Binary loaded: {binary_path}")
    print(f"[*] Arch: {elf.arch}")
    print(f"[*] Entry: {hex(elf.entry)}")
    
    # Security checks
    print(f"\n[*] Security:")
    print(f"    RELRO:   {elf.relro}")
    print(f"    Stack:   {'Canary' if elf.canary else 'No Canary'}")
    print(f"    NX:      {'Enabled' if elf.nx else 'Disabled'}")
    print(f"    PIE:     {'Enabled' if elf.pie else 'Disabled'}")
    
    # Find important symbols
    print(f"\n[*] Key Symbols:")
    for sym in ['main', 'read', 'write', 'puts', 'system', '__libc_csu_init']:
        if sym in elf.symbols:
            print(f"    {sym}: {hex(elf.symbols[sym])}")
    
    # GOT entries
    print(f"\n[*] GOT Entries:")
    for entry in ['write', 'read', 'puts', '__libc_start_main']:
        if entry in elf.got:
            print(f"    {entry}@GOT: {hex(elf.got[entry])}")
    
    # PLT entries
    print(f"\n[*] PLT Entries:")
    for entry in ['write', 'read', 'puts']:
        if entry in elf.plt:
            print(f"    {entry}@PLT: {hex(elf.plt[entry])}")
    
    # Find ret2csu gadgets
    print(f"\n[*] Finding ret2csu gadgets...")
    rop = ROP(elf)
    print(rop.dump())
    
    # Look for __libc_csu_init
    if '__libc_csu_init' in elf.symbols:
        csu_init = elf.symbols['__libc_csu_init']
        print(f"\n[*] __libc_csu_init: {hex(csu_init)}")
        
        # Typical offsets for ret2csu gadgets
        # pop rbx, rbp, r12, r13, r14, r15, ret is usually at csu_init + 0x5a
        # mov rdx, r14; mov rsi, r13; mov edi, r12d; call [r15+rbx*8] at csu_init + 0x40
        pop_gadget = csu_init + 0x5a
        mov_gadget = csu_init + 0x40
        
        print(f"[+] Estimated ret2csu gadgets:")
        print(f"    pop rbx,rbp,r12,r13,r14,r15,ret: {hex(pop_gadget)}")
        print(f"    mov rdx,r14; mov rsi,r13; ... : {hex(mov_gadget)}")
    
    # Disassemble main
    print(f"\n[*] Disassembling main...")
    # Dump csu_init bytes
    csu_addr = 0x401220 # This address might need to be adjusted based on the binary
    csu_code = elf.read(csu_addr, 100)
    print(f"CSU bytes: {csu_code.hex()}")
    if 'main' in elf.symbols:
        main_addr = elf.symbols['main']
        main_code = elf.read(main_addr, 100)
        main_code = elf.read(main_addr, 200)
        print(f"Main bytes: {main_code.hex()}")

            
except Exception as e:
    print(f"[-] Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
