import pygame
import random  # <--- 추가: 랜덤 색상을 만들기 위한 모듈

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("공 튕기기 게임")

clock = pygame.time.Clock()

# 공의 위치
x = 400
y = 300

# 공의 이동 방향
dx = 5
dy = 5

# 공의 반지름
radius = 20

# 공의 초기 색상 (빨간색)
ball_color = (255, 0, 0)  # <--- 추가: 공 색상을 저장할 변수

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 공 이동
    x += dx
    y += dy

    # 좌우 벽 충돌
    if x - radius <= 0 or x + radius >= 800:
        dx = -dx
        # <--- 추가: RGB 값을 0~255 사이 랜덤 숫자로 변경
        ball_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    # 위아래 벽 충돌
    if y - radius <= 0 or y + radius >= 600:
        dy = -dy
        # <--- 추가: RGB 값을 0~255 사이 랜덤 숫자로 변경
        ball_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    # 화면 그리기
    screen.fill((255, 255, 255))

    pygame.draw.circle(
        screen,
        ball_color,  # <--- 변경: 고정된 (255, 0, 0) 대신 색상 변수 사용
        (x, y),
        radius
    )

    pygame.display.update()

    clock.tick(60)

pygame.quit()
