from dataclasses import dataclass


@dataclass
class Color:
    r: int
    g: int
    b: int
    intensidad: int

    def RGB(self, r, g, b, i):
        def ajustar(v: int) -> int:
            if v > 255:
                v = 255
            elif v < 0:
                v = 0
            return v

        r = ajustar(r)
        g = ajustar(g)
        b = ajustar(b)

        cmd = bytes([0x31, r, g, b, 0x00, 0x00, 0x0F])
        cmd += bytes([sum(cmd) & 0xFF])

        return cmd
