import pygame
import random
import sys

# 初始化 Pygame
pygame.init()

# 游戏窗口大小
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 40 

# 颜色定义
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)

# 创建窗口
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("贪吃蛇")

# 时钟控制游戏速度
clock = pygame.time.Clock()

# 初始化蛇
snake = [
    (3 * CELL_SIZE, 2 * CELL_SIZE),
    (2 * CELL_SIZE, 2 * CELL_SIZE),
    (1 * CELL_SIZE, 2 * CELL_SIZE)
]
snake_dir = (CELL_SIZE, 0)  # 初始向右
score = 0

# 载入蛇头图片
happy_head_img = pygame.image.load("happy_snake.png").convert_alpha()
normal_head_img = pygame.image.load("snake.png").convert_alpha()
food_img = pygame.image.load("food.png").convert_alpha()
bg_img = pygame.image.load("background.png").convert()

# 如果图片不是和 CELL_SIZE 一样大，可以缩放
happy_head_img = pygame.transform.scale(happy_head_img, (CELL_SIZE, CELL_SIZE))
normal_head_img = pygame.transform.scale(normal_head_img, (CELL_SIZE, CELL_SIZE))
food_img = pygame.transform.scale(food_img, (CELL_SIZE, CELL_SIZE))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

# 生成食物
def random_food():
    return (random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE))

food = random_food()

# 绘制蛇和食物
def draw_snake(snake, has_eaten=False):
    for index, (x, y) in enumerate(snake):
        if index == 0:  # 蛇头
            if has_eaten:
                screen.blit(happy_head_img, (x, y))
            else:
                screen.blit(normal_head_img, (x, y))
        else:  # 身体
            pygame.draw.rect(screen, GREEN, (x, y, CELL_SIZE, CELL_SIZE))


def draw_food(pos):
    screen.blit(food_img, (pos[0], pos[1]))

# 主循环
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w) and snake_dir != (0, CELL_SIZE):
                snake_dir = (0, -CELL_SIZE)
            elif event.key in (pygame.K_DOWN, pygame.K_s) and snake_dir != (0, -CELL_SIZE):
                snake_dir = (0, CELL_SIZE)
            elif event.key in (pygame.K_LEFT, pygame.K_a) and snake_dir != (CELL_SIZE, 0):
                snake_dir = (-CELL_SIZE, 0)
            elif event.key in (pygame.K_RIGHT, pygame.K_d) and snake_dir != (-CELL_SIZE, 0):
                snake_dir = (CELL_SIZE, 0)

    # 移动蛇
    new_head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1]) 
    snake.insert(0, new_head)

    # 吃到食物
    if snake[0] == food:
        score += 1
        food = random_food()
    else:
        snake.pop()

    # 碰撞检测（撞墙或撞自己）
    if (snake[0][0] < 0 or snake[0][0] >= WIDTH or
        snake[0][1] < 0 or snake[0][1] >= HEIGHT or
        snake[0] in snake[1:]):
        print(f"游戏结束！得分：{score}")
        pygame.quit()
        sys.exit()

    # 绘制
    screen.blit(bg_img, (0, 0))
    draw_snake(snake)
    draw_food(food)

    # 显示分数
    font = pygame.font.SysFont(None, 30)
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(10)  # 控制速度
