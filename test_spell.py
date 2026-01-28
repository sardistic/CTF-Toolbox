import socket
import time

HOST = "<TARGET_IP>"
PORT = 39633

spell = '"Anáil nathrach, ortha bháis is beatha, do chéal déanaimh!"'




def test_first_byte():
    candidates = {
        b'\x22': '"',
        b'\x41': 'A',
        b'\x64': 'd',
        b'\x53': 'S',
        b'\x0a': '\\n',
        b'\x00': '\\x00'
    }
    
    for byte_val, label in candidates.items():
        try:
            print(f"\n--- Testing Byte: {label} (Hex: {byte_val.hex()}) ---")
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((HOST, PORT))
            s.recv(4096) # Banner
            
            s.send(byte_val)
            s.settimeout(0.5)
            try:
               resp = s.recv(1024)
               print(f"Response: {resp}")
               if b"not seem to work" in resp:
                   print("-> REJECTED")
               else:
                   print("-> ACCEPTED (or ambiguous)")
            except socket.timeout:
               print("-> TIMEOUT (ACCEPTED/WAITING)")
               
            s.close()
        except Exception as e:
            print(f"Error: {e}")

test_first_byte()


