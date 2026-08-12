import socket
import threading

HOST = "192.168.1.27"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Conectado!")

def receber():
    while True:
        try:
            msg = client.recv(1024).decode()
            if not msg:
                break
            print("\n📩 Amigo:", msg)
        except:
            break

threading.Thread(target=receber, daemon=True).start()

while True:
    msg = input("Você: ")
    client.send(msg.encode())