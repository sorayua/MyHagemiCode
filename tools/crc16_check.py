"""Zero-dependency Modbus CRC-16 calculation utility.

Algorithm parameters (CRC-16/MODBUS):
- Width: 16 bits
- Polynomial: 0x8005 (reflected: 0xA001)
- Initial value: 0xFFFF
- Input/output reflection: True (LSB-first)
- Final XOR: 0x0000
- Standard check value for b"123456789": 0x4B37
"""

from __future__ import annotations

import argparse
import sys
from typing import Union

BytesLike = Union[bytes, bytearray, memoryview]

MODBUS_CRC16_INIT = 0xFFFF
MODBUS_CRC16_POLY = 0xA001


def modbus_crc16(data: BytesLike) -> int:
    """Compute the 16-bit Modbus CRC checksum for the given byte sequence."""
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"Expected bytes-like object, got {type(data).__name__}")

    crc = MODBUS_CRC16_INIT
    for byte in bytes(data):
        crc ^= byte
        for _ in range(8):
            if crc & 0x0001:
                crc = (crc >> 1) ^ MODBUS_CRC16_POLY
            else:
                crc >>= 1
    return crc & 0xFFFF


def modbus_crc16_bytes(data: BytesLike) -> bytes:
    """Return the 2-byte Modbus CRC-16 in little-endian wire order (low byte first)."""
    return modbus_crc16(data).to_bytes(2, byteorder="little")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute Modbus CRC-16 checksum (zero external dependencies)."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="UTF-8 text string to checksum.")
    group.add_argument("--hex", dest="hex_str", help="Hexadecimal byte string (spaces allowed).")
    args = parser.parse_args(argv)

    if args.text is not None:
        payload = args.text.encode("utf-8")
    else:
        payload = bytes.fromhex(args.hex_str)

    crc = modbus_crc16(payload)
    wire = crc.to_bytes(2, byteorder="little").hex().upper()
    print(f"CRC-16/MODBUS: 0x{crc:04X} (wire little-endian: {wire[:2]} {wire[2:]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
