"""Unit tests for tools/crc16_check.py."""

import unittest

from tools.crc16_check import modbus_crc16, modbus_crc16_bytes


class TestModbusCRC16(unittest.TestCase):
    def test_standard_vector(self) -> None:
        """Verify standard CRC-16/MODBUS check vector b'123456789' -> 0x4B37."""
        data = b"123456789"
        self.assertEqual(modbus_crc16(data), 0x4B37)
        self.assertEqual(modbus_crc16_bytes(data), b"\x37\x4b")

    def test_empty_input(self) -> None:
        self.assertEqual(modbus_crc16(b""), 0xFFFF)
        self.assertEqual(modbus_crc16_bytes(b""), b"\xff\xff")

    def test_modbus_rtu_read_holding_registers_frame(self) -> None:
        """Verify a standard Modbus RTU frame: slave=01, func=03, addr=0000, qty=000A."""
        frame = bytes.fromhex("01 03 00 00 00 0A")
        self.assertEqual(modbus_crc16(frame), 0xCDC5)
        self.assertEqual(modbus_crc16_bytes(frame), b"\xc5\xcd")

    def test_bytearray_and_memoryview(self) -> None:
        self.assertEqual(modbus_crc16(bytearray(b"123456789")), 0x4B37)
        self.assertEqual(modbus_crc16(memoryview(b"123456789")), 0x4B37)

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            modbus_crc16("123456789")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
