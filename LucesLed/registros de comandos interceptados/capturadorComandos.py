from scapy.all import sniff
from scapy.layers.inet import IP, TCP
from scapy.packet import Raw
import re

patron_hex = re.compile(rb'"hexData"\s*:\s*"([0-9a-fA-F]+)"')
patron_mac = re.compile(rb'"macAddress"\s*:\s*"([0-9a-fA-F]+)"')

def capturar(pkt):
    if not pkt.haslayer(IP) or not pkt.haslayer(TCP) or not pkt.haslayer(Raw):
        return

    data = bytes(pkt[Raw].load)

    if b"hexData" not in data and b"sendCommandBatch" not in data:
        return

    print("\n========= POSIBLE COMANDO =========")
    print(pkt.summary())

    hex_match = patron_hex.search(data)
    mac_match = patron_mac.search(data)

    if mac_match:
        print("MAC:", mac_match.group(1).decode())

    if hex_match:
        hex_data = hex_match.group(1).decode()
        print("hexData:", hex_data)
        print("Bytes:", list(bytes.fromhex(hex_data)))
        print(f'Python: bytes.fromhex("{hex_data}")')

        cmd = bytes.fromhex(hex_data)

        if len(cmd) >= 8 and cmd[0] == 0x31:
            print("Tipo: RGB")
            print(f"R={cmd[1]}, G={cmd[2]}, B={cmd[3]}, W={cmd[4]}")
    else:
        print("Contiene sendCommandBatch, pero no hexData en este paquete.")

print("Capturando tráfico HTTP con comandos Magic Home...")

sniff(
    filter="tcp and port 80",
    prn=capturar,
    store=False
)