import threading, pygame, socket, sys
from const import PORT

bucket = (300, 200)
playing = True
paused = False

def get_local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except:
        ip = "127.0.0.1"
    s.close()
    return ip

def GameThread():
    pygame.init()
    background = (204, 230, 255)
    shapeColor = (0, 51, 204)
    shapeColorOver = (255, 0, 204)
    
    fps = pygame.time.Clock()
    screen_size = screen_width, screen_height = 600, 400
    rect2 = pygame.Rect(0, 0, 75, 75)
    rect1 = pygame.Rect(0, 0, 25, 25)
    screen = pygame.display.set_mode(screen_size)
    pygame.display.set_caption('Welcome to CCN games')
    
    colorRect = (shapeColor)
    colorRect2 = (shapeColorOver)
    global posx 
    global posy 
    global playing
    while playing:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                #playing = False
                sys.exit(0)

        screen.fill(background)
        rect1.center = bucket
        collision = rect1.colliderect(rect2)
        pygame.draw.rect(screen, colorRect, rect1)
        if collision:
            pygame.draw.rect(screen, colorRect2, rect2, 6, 1)
        else:
            pygame.draw.rect(screen, colorRect, rect2, 6, 1)
        pygame.display.update()
        fps.tick(60)


def server_program() -> None:
    global playing, bucket, paused
    posx, posy = bucket

    server_socket = socket.socket()
    try:
        server_socket.bind(("0.0.0.0", PORT))
    except:
        print("Unable to bind to port " + str(PORT))
        playing = False
        sys.exit(1)
    
    print("\nServer enabled at " + get_local_ip() + ":" + str(PORT))
    print("Waiting for connection...")
    server_socket.listen(2)

    conn, address = server_socket.accept()
    print("Connection from client at " + address[0] + ":" + str(address[1]))    

    data = None
    while playing:
        try:     
            data = conn.recv(1024).decode()
        except:
            playing = False
            conn.close()
            print("Client disconnected. Quitting game...")
        
        print("Input received: " + str(data))
        if(data == 'w'):
            posy -= 10
        if(data == 's'):
            posy += 10
        if(data == 'a'):
            posx -= 10
        if(data == 'd'):
            posx += 10
        if(data == 'enter'):
            paused = not paused
        if(data == 'esc'):
            playing = False
            conn.close()
            print("Quitting game...")
        
        bucket = (posx, posy)

if __name__ == '__main__':
    threading.Thread(target=server_program).start()
    threading.Thread(target=GameThread).start()