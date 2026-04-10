import pygame
import sys

pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Game Ping Pong")

black = (0, 0, 0)
white = (255, 255, 255)

paddle_width, paddle_height = 10, 200
ball_size = 16

font = pygame.font.Font(None, 50)
big_font = pygame.font.Font(None, 80)

win_score = 5

def reset_game():
    global A_score, B_score, ball_speed_x, ball_speed_y, game_state

    A_score = 0
    B_score = 0

    ball.center = (width//2, height//2)

    ball_speed_x = 8
    ball_speed_y = 8

    game_state = "play"

A_paddle = pygame.Rect(50, height//2 - paddle_height//2, paddle_width, paddle_height)
B_paddle = pygame.Rect(width - 50 - paddle_width, height//2 - paddle_height//2, paddle_width, paddle_height)
ball = pygame.Rect(width//2, height//2, ball_size, ball_size)

ball_speed_x = 8
ball_speed_y = 8

A_score = 0
B_score = 0

game_state = "menu"
winner_text = ""

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if game_state == "menu":
                if event.key == pygame.K_RETURN:
                    reset_game()

            elif game_state == "game_over":
                if event.key == pygame.K_r:
                    reset_game()

    screen.fill(black)

    if game_state == "menu":
        title = big_font.render("PING PONG", True, white)
        start_text = font.render("Press ENTER to Start", True, white)

        screen.blit(title, (width//2 - 200, height//3))
        screen.blit(start_text, (width//2 - 200, height//2))

    elif game_state == "play":
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and A_paddle.top > 0:
            A_paddle.y -= 8
        if keys[pygame.K_s] and A_paddle.bottom < height:
            A_paddle.y += 8
        if keys[pygame.K_UP] and B_paddle.top > 0:
            B_paddle.y -= 8
        if keys[pygame.K_DOWN] and B_paddle.bottom < height:
            B_paddle.y += 8

        ball.x += ball_speed_x
        ball.y += ball_speed_y

        if ball.top <= 0 or ball.bottom >= height:
            ball_speed_y = -ball_speed_y

        if ball.colliderect(A_paddle):
            ball_speed_x = abs(ball_speed_x)
            ball_speed_y += (ball.centery - A_paddle.centery) // 10

        if ball.colliderect(B_paddle):
            ball_speed_x = -abs(ball_speed_x)
            ball_speed_y += (ball.centery - B_paddle.centery) // 10

        if ball.left <= 0:
            A_score += 1
            ball.center = (width//2, height//2)
            ball_speed_x = -ball_speed_x

        if ball.right >= width:
            B_score += 1
            ball.center = (width//2, height//2)
            ball_speed_x = -ball_speed_x

        if A_score >= win_score:
            winner_text = "A PLAYER MENANG!"
            game_state = "game_over"

        if B_score >= win_score:
            winner_text = "B PLAYER MENANG!"
            game_state = "game_over"

        pygame.draw.rect(screen, white, A_paddle)
        pygame.draw.rect(screen, white, B_paddle)
        pygame.draw.ellipse(screen, white, ball)
        pygame.draw.aaline(screen, white, (width//2, 0), (width//2, height))

        A_text = font.render(str(A_score), True, white)
        B_text = font.render(str(B_score), True, white)

        screen.blit(A_text, (width//4, 20))
        screen.blit(B_text, (width*3//4, 20))

    elif game_state == "game_over":
        win_text = big_font.render(winner_text, True, white)
        restart_text = font.render("Press R to Restart", True, white)

        screen.blit(win_text, (width//2 - 250, height//3))
        screen.blit(restart_text, (width//2 - 200, height//2))

    pygame.display.flip()
    clock.tick(60)