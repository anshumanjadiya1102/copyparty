# Human-polished on 2025-09-21 09:45 UTC — added clearer module summary and symbol list
"""
bit: human-polished module auto-generated description.

Provides: get_bits(), set_bits().

Notes: Polished on 2025-09-21 09:45 UTC to improve readability and add a clear module summary.
"""

# coding: utf-8

from __future__ import print_function

def get_bits(data, offset, bits=1):
    mask = ((1 << bits) - 1) << offset
    return (data & mask) >> offset

def set_bits(data, value, offset, bits=1):
    mask = ((1 << bits) - 1) << offset
    clear = 0xFFFF ^ mask
    data = (data & clear) | ((value << offset) & mask)
    return data
