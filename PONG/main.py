
import pygame
import sys
from paddle import Paddle
from ball import Ball

# Game settings
WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

MENU_OPTIONS = ["Auto Play", "1 Player vs Computer", "2 Player", "Controls", "Quit"]

def draw_menu(selected):
    screen.fill(BLACK)
    title = font.render("PONG MENU", True, WHITE)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))
    for i, option in enumerate(MENU_OPTIONS):
        color = WHITE if i == selected else (150, 150, 150)
        text = font.render(option, True, color)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 180 + i * 60))
    pygame.display.flip()

def run_menu():
    selected = 0
    while True:
        draw_menu(selected)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(MENU_OPTIONS)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(MENU_OPTIONS)
                elif event.key == pygame.K_RETURN:
                    return selected
        clock.tick(FPS)

def draw_controls():
    screen.fill(BLACK)
    title = font.render("Controls", True, WHITE)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))
    controls = [
        "Left Paddle: W (up), S (down)",
        "Right Paddle: Up Arrow (up), Down Arrow (down)",
        "ESC: Return to Menu"
    ]
    for i, line in enumerate(controls):
        text = font.render(line, True, WHITE)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 180 + i * 60))
    info = font.render("Press any key to return", True, (150, 150, 150))
    screen.blit(info, (WIDTH // 2 - info.get_width() // 2, 400))
    pygame.display.flip()

def show_controls():
    draw_controls()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                waiting = False
        clock.tick(FPS)

def draw_game(left_paddle, right_paddle, ball, left_score, right_score):
    screen.fill(BLACK)
    left_paddle.draw(screen)
    right_paddle.draw(screen)
    ball.draw(screen)
    left_text = font.render(str(left_score), True, WHITE)
    right_text = font.render(str(right_score), True, WHITE)
    screen.blit(left_text, (WIDTH // 4, 20))
    screen.blit(right_text, (WIDTH * 3 // 4, 20))
    pygame.display.flip()

def play_game(mode):
    left_paddle = Paddle(20, HEIGHT // 2 - 60)
    right_paddle = Paddle(WIDTH - 30, HEIGHT // 2 - 60)
    ball = Ball(WIDTH // 2, HEIGHT // 2)
    left_score = 0
    right_score = 0
    ai_speed = 7
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

        keys = pygame.key.get_pressed()
        # 2 Player mode
        if mode == 2:
            if keys[pygame.K_w]:
                left_paddle.move(-10)
            if keys[pygame.K_s]:
                left_paddle.move(10)
            if keys[pygame.K_UP]:
                right_paddle.move(-10)
            if keys[pygame.K_DOWN]:
                right_paddle.move(10)
        # 1 Player vs Computer
        elif mode == 1:
            if keys[pygame.K_w]:
                left_paddle.move(-10)
            if keys[pygame.K_s]:
                left_paddle.move(10)
            # Simple AI for right paddle
            if ball.rect.centery < right_paddle.rect.centery:
                right_paddle.move(-ai_speed)
            elif ball.rect.centery > right_paddle.rect.centery:
                right_paddle.move(ai_speed)
        # Auto Play
        elif mode == 0:
            # Simple AI for both paddles
            if ball.rect.centery < left_paddle.rect.centery:
                left_paddle.move(-ai_speed)
            elif ball.rect.centery > left_paddle.rect.centery:
                left_paddle.move(ai_speed)
            if ball.rect.centery < right_paddle.rect.centery:
                right_paddle.move(-ai_speed)
            elif ball.rect.centery > right_paddle.rect.centery:
                right_paddle.move(ai_speed)

        ball.move()
        # Ball collision with paddles
        if ball.rect.colliderect(left_paddle.rect):
            ball.bounce()
        if ball.rect.colliderect(right_paddle.rect):
            ball.bounce()
        # Ball out of bounds
        if ball.rect.left <= 0:
            right_score += 1
            ball.reset(WIDTH // 2, HEIGHT // 2)
        if ball.rect.right >= WIDTH:
            left_score += 1
            ball.reset(WIDTH // 2, HEIGHT // 2)

        draw_game(left_paddle, right_paddle, ball, left_score, right_score)
        clock.tick(FPS)

def main():
    while True:
        mode = run_menu()
        if mode == 4:
            pygame.quit()
            sys.exit()
        elif mode == 3:
            show_controls()
        else:
            play_game(mode)

if __name__ == "__main__":
    main()
