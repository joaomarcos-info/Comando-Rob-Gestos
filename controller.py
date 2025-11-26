import serial
import time
import json

try:
    bt = serial.Serial("COM3", 9600)   # AJUSTAR A PORTA COM
    time.sleep(2)
    print("[INFO] Bluetooth conectado")
except:
    bt = None
    print("[ERRO] Bluetooth não conectado")

# envia um comando JSON para o carrinho
def send(cmd, ms=200):
    if not bt:
        print("[ERRO] Bluetooth indisponível")
        return
    
    mensagem = {"cmd": cmd, "ms": ms}
    bt.write((json.dumps(mensagem) + "\n").encode())
    print("Enviado:", mensagem)
