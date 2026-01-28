
hex_str = "41574c8d3d7f2b000041564989d641554989f541544189fc55488d2d702b0000534c29fd4883ec08e8b3fdffff48c1fd03741b31db0f1f004c89f24c89ee4489e741ff14df4883c3014839dd75ea4883c4085b5d415c415d415e415fc30f1f00c3000000"
bytes_data = bytes.fromhex(hex_str)

# CSU_POP sequence: pop rbx, rbp, r12, r13, r14, r15, ret
# 5b 5d 41 5c 41 5d 41 5e 41 5f c3
pop_seq = bytes.fromhex("5b5d415c415d415e415fc3")
idx_pop = bytes_data.find(pop_seq)
print(f"POP sequence index: {idx_pop}")
print(f"POP Address: {hex(0x401220 + idx_pop)}")

# CSU_MOV sequence: mov rdx, r14; mov rsi, r13; mov edi, r12d; call ...
# 4c 89 f2 4c 89 ee 44 89 e7 41 ff 14 df
mov_seq = bytes.fromhex("4c89f24c89ee4489e741ff14df")
idx_mov = bytes_data.find(mov_seq)
print(f"MOV sequence index: {idx_mov}")
print(f"MOV Address: {hex(0x401220 + idx_mov)}")
