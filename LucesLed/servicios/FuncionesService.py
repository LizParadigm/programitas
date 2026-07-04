from ..modelos import Color


class FuncionesService:
    def regular(self, color: Color) -> Color:
        try:
            def regularValor(valor: int) -> int:
                if valor > 255:
                    valor = 255
                elif valor < 0:
                    valor = 0
                return valor

            def aplicarBrillo(valor: int) -> int:
                return int((color.intensidad * valor) / 100)

            r = aplicarBrillo(regularValor(color.r))
            g = aplicarBrillo(regularValor(color.g))
            b = aplicarBrillo(regularValor(color.b))

            c_reg = Color(r, g, b, color.intensidad)

            return c_reg
        except Exception as e:
            print("errorsito", e)
