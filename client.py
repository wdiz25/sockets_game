from keyboard import is_pressed
from socket import socket
from time import sleep

PORT = 5000
SLEEP_TIME = 0.03
BANNER = [
    r"   _____            _        _          _____                       ",
    r"  / ____|          | |      | |        / ____|                      ",
    r" | (___   ___   ___| | _____| |_ ___  | |  __  __ _ _ __ ___   ___  ",
    r"  \___ \ / _ \ / __| |/ / _ \ __/ __| | | |_ |/ _` | '_ ` _ \ / _ \ ",
    r"  ____) | (_) | (__|   <  __/ |_\__ \ | |__| | (_| | | | | | |  __/ ",
    r" |_____/ \___/ \___|_|\_\___|\__|___/  \_____|\__,_|_| |_| |_|\___| ",
    "\n",
]

def client_program():
    for line in BANNER:
        print(line)
    host = input("Enter host IP address (or press Enter to connect to this machine): ")
    if not host:
        host = "127.0.0.1"
    print("Connecting to server at " + host + ":" + str(PORT))

    client_socket = socket()
    try:
        client_socket.connect((host, PORT))
    except:
        print("Unable to connect to server at " + host + ":" + str(PORT))
        return

    print("Connected to server at " + host + ":" + str(PORT))
    print("Welcome! Use WASD to move the bucket. Press Enter to pause/resume the game. Press Esc to quit.")

    playing = True
    while playing:
        if is_pressed('w'):
            client_socket.send('w'.encode())
            sleep(SLEEP_TIME)
        if is_pressed('a'):
            client_socket.send('a'.encode())
            sleep(SLEEP_TIME)
        if is_pressed('s'):
            client_socket.send('s'.encode())
            sleep(SLEEP_TIME)
        if is_pressed('d'):
            client_socket.send('d'.encode())
            sleep(SLEEP_TIME)
        if is_pressed("enter"):
            client_socket.send("enter".encode())
        if is_pressed("esc"):
            playing = False
            client_socket.send("esc".encode())
            
    client_socket.close()

if __name__ == '__main__':
    client_program()