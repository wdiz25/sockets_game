import keyboard
import socket
import time
from const import BANNER, PORT, DEBUG

playing = True

def send_key(client_socket, key: str) -> None:
    if DEBUG:
        print("Sent key: " + key)
    try:
        client_socket.send((key + '\n').encode())
    except Exception:
        print("Server disconnected. Quitting game...")
        global playing
        playing = False

def client_program() -> None:
    for line in BANNER:
        print(line)
    host = input("Enter host IP address (or press Enter to connect to this machine): ")
    if not host:
        host = "127.0.0.1"
    print("Connecting to server at " + host + ":" + str(PORT))

    client_socket = socket.socket()
    client_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    try:
        client_socket.connect((host, PORT))
    except:
        print("Unable to connect to server at " + host + ":" + str(PORT))
        return

    print("Connected to server at " + host + ":" + str(PORT))
    print("Welcome! Use WASD to move the bucket. Press Enter to pause/resume the game. Press Esc to quit.")

    def on_release_send(event):
        if event.name in ['enter', 'esc']:
            send_key(client_socket, event.name)
        if event.name == 'esc':
            global playing
            playing = False
    keyboard.on_release(on_release_send)
    while playing:
        if keyboard.is_pressed('w'):
            send_key(client_socket, 'w')
        if keyboard.is_pressed('s'):
            send_key(client_socket, 's')
        if keyboard.is_pressed('a'):
            send_key(client_socket, 'a')
        if keyboard.is_pressed('d'):
            send_key(client_socket, 'd')
        time.sleep(0.03)

    client_socket.close()
    print("Thanks for playing!")

if __name__ == '__main__':
    client_program()