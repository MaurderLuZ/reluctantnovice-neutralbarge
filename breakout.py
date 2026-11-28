"""Breakout in pygame. Left/Right to move, R to restart."""
import pygame

W, H = 720, 540
pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Breakout")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 34)
COLORS = [(244, 63, 94), (249, 115, 22), (234, 179, 8), (34, 197, 94), (59, 130, 246), (168, 85, 247)]


def build_bricks():
    return [
        (pygame.Rect(16 + col * 69, 60 + row * 26, 63, 20), color)
        for row, color in enumerate(COLORS)
        for col in range(10)
    ]


def reset():
    paddle = pygame.Rect(W // 2 - 60, H - 40, 120, 14)
    ball = pygame.Rect(W // 2 - 8, H - 70, 16, 16)
    return paddle, ball, [5, -5], build_bricks(), 3, 0


paddle, ball, speed, bricks, lives, score = reset()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and (lives == 0 or not bricks):
            paddle, ball, speed, bricks, lives, score = reset()

    playing = lives > 0 and len(bricks) > 0
    if playing:
        keys = pygame.key.get_pressed()
        paddle.x += (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * 9
        paddle.clamp_ip(screen.get_rect())

        ball.x += speed[0]
        if ball.left <= 0 or ball.right >= W:
            speed[0] = -speed[0]
            ball.clamp_ip(screen.get_rect())
        ball.y += speed[1]
        if ball.top <= 0:
            speed[1] = abs(speed[1])
        hit = next((brick for brick in bricks if ball.colliderect(brick[0])), None)
        if hit:
            bricks.remove(hit)
            speed[1] = -speed[1]
            score += 10
        if ball.colliderect(paddle) and speed[1] > 0:
            speed[1] = -abs(speed[1])
            speed[0] = max(-8, min(8, (ball.centerx - paddle.centerx) // 8)) or 1
        if ball.top > H:
            lives -= 1
            ball.center = (paddle.centerx, H - 70)
            speed = [5, -5]

    screen.fill((17, 17, 27))
    for rect, color in bricks:
        pygame.draw.rect(screen, color, rect, border_radius=5)
    pygame.draw.rect(screen, (226, 232, 240), paddle, border_radius=7)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    screen.blit(font.render(f"Score {score}   Lives {lives}", True, (203, 213, 225)), (16, 18))
    if not playing:
        message = "You win! Press R" if not bricks else "Game over - press R"
        text = font.render(message, True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(W // 2, H // 2 + 60)))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
