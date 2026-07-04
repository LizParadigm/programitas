class Protocolo:
    @staticmethod
    def rgb(r, g, b) -> bytes:
        cmd = bytes([0x31, r, g, b, 0x00, 0x00, 0x0F])
        return Protocolo.checksum(cmd)

    @staticmethod
    def encender() -> bytes:
        cmd = bytes([0x3B, 0x23, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
        return Protocolo.checksum(cmd)

    @staticmethod
    def apagar() -> bytes:
        cmd = bytes([0x3B, 0x24, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])
        return Protocolo.checksum(cmd)

    @staticmethod
    def checksum(byte) -> bytes:
        return byte + bytes([sum(byte) & 0xFF])
