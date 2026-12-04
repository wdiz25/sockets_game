import keyboard, socket, time
from const import BANNER, SLEEP_TIME, PORT

def client_program() -> None:
    for line in BANNER:
        print(line)
    host = input("Enter host IP address (or press Enter to connect to this machine): ")
    if not host:
        host = "127.0.0.1"
    print("Connecting to server at " + host + ":" + str(PORT))

    client_socket = socket.socket()
    try:
        client_socket.connect((host, PORT))
    except:
        print("Unable to connect to server at " + host + ":" + str(PORT))
        return

    print("Connected to server at " + host + ":" + str(PORT))
    print("Welcome! Use WASD to move the bucket. Press Enter to pause/resume the game. Press Esc to quit.")

    playing = True
    while playing:
        if keyboard.is_pressed('w'):
            client_socket.send('w'.encode())
            time.sleep(SLEEP_TIME)
        if keyboard.is_pressed('a'):
            client_socket.send('a'.encode())
            time.sleep(SLEEP_TIME)
        if keyboard.is_pressed('s'):
            client_socket.send('s'.encode())
            time.sleep(SLEEP_TIME)
        if keyboard.is_pressed('d'):
            client_socket.send('d'.encode())
            time.sleep(SLEEP_TIME)
        if keyboard.is_pressed("enter"):
            client_socket.send("enter".encode())
        if keyboard.is_pressed("esc"):
            playing = False
            client_socket.send("esc".encode())
            
    client_socket.close()
    print("Thanks for playing!")

if __name__ == '__main__':
    client_program()