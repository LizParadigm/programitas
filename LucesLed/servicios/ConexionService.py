import socket
import subprocess


class ConexionService():
    def __init__(self, ip, puerto) -> None:
        self.configurar(ip, puerto)

    def configurar(self, ip, puerto) -> None:
        def prueba_ping() -> bool:
            resultado = subprocess.run(
                ["ping", "-n", "1", ip],
                capture_output=True,
                text=True
            )
            if resultado.returncode == 0:
                return True
            else:
                return False

        def establecer_conexion():
            try:
                print("Ping devuelto")
                self.socket.connect((self.ip, self.puerto))
            except Exception as e:
                print("Error al establecer conexion (ConexionService.py funcion establecer_conexion)", e)

        estado = prueba_ping()

        if estado:
            self.ip = ip
            self.puerto = puerto

            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            establecer_conexion()

    def enviar_color(self, cmd) -> None:
        print("se enviara: ", cmd)
        try:
            self.socket.send(cmd)
        except Exception as e:
            print("error: ",e)
