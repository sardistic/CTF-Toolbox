from pwn import *
import sys

# Path to libc
libc_path = r"c:\Users\User\Downloads\pwn_orb (1)\challenge\glibc\libc.so.6"

try:
    print(f"Loading {libc_path}...")
    libc = ELF(libc_path, checksec=False)
    
    print("\n[+] Libc Loaded")
    
    # Symbols
    # Check simple ones
    offsets = {}
    for sym in ['write', 'system', 'read', 'puts']:
        if sym in libc.symbols:
            offsets[sym] = libc.symbols[sym]
            print(f"{sym}: {hex(offsets[sym])}")
            
    # String /bin/sh
    strs = list(libc.search(b"/bin/sh"))
    if strs:
        print(f"/bin/sh: {hex(strs[0])}")
        offsets['bin_sh'] = strs[0]
        
    # POP RDI
    # We can't use ROP(libc) easily without objdump to Auto-Find.
    # But we can SEARCH for the bytecode: pop rdi; ret -> 5f c3
    pop_rdi = list(libc.search(b"\x5f\xc3"))
    if pop_rdi:
        print(f"pop rdi; ret: {hex(pop_rdi[0])}")
        offsets['pop_rdi'] = pop_rdi[0]
        
    # POP RSI
    # pop rsi; ret -> 5e c3 (unlikely to be alone, usually pop rsi; pop r15; ret etc)
    # pop rsi; ret is rare. pop rsi; pop r15; ret is common (5e 41 5f c3)
    pop_rsi = list(libc.search(b"\x5e\xc3"))
    if pop_rsi:
         print(f"pop rsi; ret: {hex(pop_rsi[0])}")
         
except Exception as e:
    print(f"Error: {e}")
