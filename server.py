import sys
import threading
import pygame
import socket
import random
from const import *

bucket_position = STARTING_POSITION
quit = False
paused = True
game_over = False
score = 0

def get_local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except:
        ip = "127.0.0.1"
    s.close()
    return ip

def move_bucket(x: int, y: int) -> None:
    global paused, bucket_position
    if paused: return
    posx, posy = bucket_position
    posx += int(BUCKET_SPEED * (score * 0.04 + 1) * x)
    posy += int(BUCKET_SPEED * (score * 0.04 + 1) * y)
    if (posx < SCREEN_SIZE[0] and posx >= 0 and 
        posy < SCREEN_SIZE[1] and posy >= 100):
        bucket_position = (posx, posy)

def game() -> None:
    global quit, paused, game_over, score, bucket_position
    pygame.init()
    clock   = pygame.time.Clock()
    bucket  = pygame.Rect(0, 0, BUCKET_SIZE[0], BUCKET_SIZE[1])
    ball    = pygame.Rect(0, 0, BALL_SIZE[0], BALL_SIZE[1])
    screen  = pygame.display.set_mode(SCREEN_SIZE)
    font    = pygame.font.SysFont(None, 36)
    overlay = pygame.Surface(SCREEN_SIZE)
    overlay.fill(OVERLAY_COLOR)
    pygame.display.set_caption('Socket Ninja - Connect to ' + get_local_ip() + ":" + str(PORT))
    new_ball = True
    ball_color = (0, 0, 0)
    
    while not quit:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        if new_ball:
            new_ball = False
            ball.center = (random.randint(0, SCREEN_SIZE[0]), 0)
            ball_color = BALL_COLORS[random.randint(0, len(BALL_COLORS) - 1)]
        elif not paused and not game_over:
            ball.y += int(GRAVITY * (score * 0.05 + 1))
            if ball.bottom >= SCREEN_SIZE[1]:
                new_ball = True
                game_over = True

        bucket.center = bucket_position

        screen.fill(BG_COLOR)
        pygame.draw.rect(screen, BUCKET_COLOR, bucket)
        pygame.draw.rect(screen, ball_color, ball)

        score_display = font.render("Score: " + str(score), True, FONT_COLOR)
        screen.blit(score_display, (10, 10))

        collision = bucket.colliderect(ball)
        if collision:
            new_ball = True
            score += 1

        if paused:
            screen.blit(overlay, (0, 0))
            paused_msg = font.render("Paused: Press Enter to Start", True, FONT_COLOR)
            paused_msg_rect = paused_msg.get_rect(center=(SCREEN_SIZE[0]/2, SCREEN_SIZE[1]/2))
            screen.blit(paused_msg, paused_msg_rect)

        if game_over:
            screen.blit(overlay, (0, 0))
            game_over_msg = font.render("Score: " + str(score) + " - Press Enter to Try Again", True, FONT_COLOR)
            game_over_msg_rect = game_over_msg.get_rect(center=(SCREEN_SIZE[0]/2, SCREEN_SIZE[1]/2))
            screen.blit(game_over_msg, game_over_msg_rect)

        pygame.display.update()
        clock.tick(60)

def server_program() -> None:
    global quit, paused, game_over, score, bucket_position

    server_socket = socket.socket()
    try:
        server_socket.bind(("0.0.0.0", PORT))
    except:
        quit = True
        print("Unable to bind to port " + str(PORT))
        return
    
    print("Server enabled at " + get_local_ip() + ":" + str(PORT))
    print("Waiting for connection...")
    server_socket.listen(2)

    conn, address = server_socket.accept()
    print("Connection from client at " + address[0] + ":" + str(address[1]))  

    data = ""
    while not quit:
        try:     
            data = conn.recv(1024).decode()
        except:
            quit = True
            conn.close()
            print("Client disconnected. Quitting game...")
        
        for d in data.splitlines():
            if DEBUG:
                print("Input received: " + str(d))
            if(d == 'w'):
                move_bucket(0, -1)
            if(d == 's'):
                move_bucket(0, 1)
            if(d == 'a'):
                move_bucket(-1, 0)
            if(d == 'd'):
                move_bucket(1, 0)
            if(d == 'enter'):
                if not game_over:
                    paused = not paused
                else:
                    game_over = False
                    score = 0
                    bucket_position = STARTING_POSITION
            if(d == 'esc'):
                quit = True
                conn.close()
                print("Quitting game...")

if __name__ == '__main__':
    threading.Thread(target=server_program, daemon=True).start()
    threading.Thread(target=game).start()