hex_str = "22416ec3a1696c206e617468726163682c206f72746861206268c3a16973206973206265617468612c20646f206368c3a9616c2064c3a9616e61696d682122"
spell = '"Anáil nathrach, ortha bháis is beatha, do chéal déanaimh!"'
print(f"Hex form len: {len(hex_str)//2}")
print(f"Spell len: {len(spell.encode('utf-8'))}")
print(f"Spell hex: {spell.encode('utf-8').hex()}")
print(f"Match: {hex_str == spell.encode('utf-8').hex()}")
