import pygame
import random
import sys

# 初始化 Pygame
pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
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
snake = []
snake_dir = (CELL_SIZE, 0)
score = 0
food = (0, 0)
happy_time = 0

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

def load_music():
    pygame.mixer.music.load("bgm.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)  # 循环播放

# 生成食物
def random_food():
    return (random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE))

def reset_game():
    global snake, snake_dir, score, food, happy_time
    snake = [
    (3 * CELL_SIZE, 2 * CELL_SIZE),
    (2 * CELL_SIZE, 2 * CELL_SIZE),
    (1 * CELL_SIZE, 2 * CELL_SIZE)
]
    
    snake_dir = (CELL_SIZE, 0)
    score = 0
    food = random_food()
    happy_time = 0

# 绘制蛇和食物
def draw_snake(snake):
    global happy_time
    for index, (x, y) in enumerate(snake):
        if index == 0:  # 蛇头
            if happy_time >0:
                screen.blit(happy_head_img, (x, y))
                happy_time -=1
            else:
                screen.blit(normal_head_img, (x, y))
        else:  # 身体
            pygame.draw.rect(screen, GREEN, (x, y, CELL_SIZE, CELL_SIZE))


def draw_food(pos):
    screen.blit(food_img, (pos[0], pos[1]))

def draw_button(rect,text,hovered,font):
    color = (170,170,170) if hovered else (100,100,100)
    pygame.draw.rect(screen,color,rect,border_radius=8)
    text_surf = font.render(text,True,WHITE) 
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf,text_rect)

def game_start_screen():
    title_font = pygame.font.SysFont(None, 64)
    text_font  = pygame.font.SysFont(None, 36)
    btn_font   = pygame.font.SysFont(None, 32) 
    # 按钮布局
    btn_w, btn_h = 200, 60
    gap = 40
    start_rect = pygame.Rect(0, 0, btn_w, btn_h)
    quit_rect  = pygame.Rect(0, 0, btn_w, btn_h)
    # 两个按钮水平排布
    start_rect.center = (WIDTH // 2 - (btn_w // 2 + gap), HEIGHT // 2 + 100)
    quit_rect.center  = (WIDTH // 2 + (btn_w // 2 + gap), HEIGHT // 2 + 100)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    pygame.quit()
                    sys.exit()
                if event.key in (pygame.K_RETURN, pygame.K_s):
                    return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if start_rect.collidepoint(event.pos):
                    return
                if quit_rect.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

        mouse_pos = pygame.mouse.get_pos()
        h_start = start_rect.collidepoint(mouse_pos)
        h_quit  = quit_rect.collidepoint(mouse_pos)

        # 绘制开始界面
        screen.blit(bg_img, (0, 0))

        title = title_font.render("Snake", True, WHITE)
        info  = text_font.render("up down right left or WASD To Control", True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
        screen.blit(info,  info.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 10)))

        draw_button(start_rect, "Start (Enter / S)", h_start, btn_font)
        draw_button(quit_rect,  "Quit (Esc / Q)",   h_quit,   btn_font)

        pygame.display.flip()
        clock.tick(30)

def game_over_screen(score):
    title_font = pygame.font.SysFont(None, 64)
    text_font  = pygame.font.SysFont(None, 36)
    btn_font   = pygame.font.SysFont(None, 32) 
    # 按钮布局
    btn_w, btn_h = 200, 60
    gap = 40
    restart_rect = pygame.Rect(0, 0, btn_w, btn_h)
    quit_rect    = pygame.Rect(0, 0, btn_w, btn_h)
    # 两个按钮水平排布
    restart_rect.center = (WIDTH // 2 - (btn_w // 2 + gap), HEIGHT // 2 + 100)
    quit_rect.center    = (WIDTH // 2 + (btn_w // 2 + gap), HEIGHT // 2 + 100)

    # 半透明遮罩（可选）
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    return False
                if event.key in (pygame.K_r, pygame.K_RETURN):
                    return True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if restart_rect.collidepoint(event.pos):
                    return True
                if quit_rect.collidepoint(event.pos):
                    return False

        mouse_pos = pygame.mouse.get_pos()
        h_restart = restart_rect.collidepoint(mouse_pos)
        h_quit    = quit_rect.collidepoint(mouse_pos)

        # 绘制结算界面
        screen.blit(bg_img, (0, 0))
        screen.blit(overlay, (0, 0))

        title = title_font.render("END", True, WHITE)
        info  = text_font.render(f"Score:{score}", True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
        screen.blit(info,  info.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 10)))

        draw_button(restart_rect, "Restrat (R / Enter)", h_restart, btn_font)
        draw_button(quit_rect,    "Quit (Esc / Q)",      h_quit,    btn_font)

        pygame.display.flip()
        clock.tick(30)

game_start_screen()
load_music()
# 主循环
while True:
    reset_game()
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
            happy_time = 5 #吃到食物后蛇头变开心5帧
        else:
            snake.pop()

        # 碰撞检测（撞墙或撞自己）
        hit_wall = (snake[0][0] < 0 or snake[0][0] >= WIDTH or
                        snake[0][1] < 0 or snake[0][1] >= HEIGHT)
        hit_self = (snake[0] in snake[1:])
        if hit_wall or hit_self:
                # 进入结算界面
                restart = game_over_screen(score)
                if restart:
                    break  # 跳出本局循环，重新 reset_game() 开新一局
                else:
                    pygame.quit(); sys.exit()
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
