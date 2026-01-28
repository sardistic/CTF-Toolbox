import re

path = r"c:\Users\User\Downloads\New folder\orb"
min_len = 4

with open(path, "rb") as f:
    data = f.read()

strings = re.findall(b"[ -~]{" + str(min_len).encode() + b",}", data)
for s in strings:
    print(s.decode())
