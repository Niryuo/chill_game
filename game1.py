import pygame
import random
import sys
import time

# Инициализация Pygame
pygame.init()

# Размеры окна
WIDTH, HEIGHT = 800, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Click the Circles")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Параметры игры
circle_radius = 30
circle_color = RED
circle_position = (
    random.randint(circle_radius, WIDTH - circle_radius),
    random.randint(circle_radius, HEIGHT - circle_radius)
)
score = 0
font = pygame.font.Font(None, 36)

# Время игры (в секундах)
game_duration = 30
start_time = time.time()

def draw_circle(position):
    pygame.draw.circle(window, circle_color, position, circle_radius)

def draw_score(score):
    score_text = font.render(f"Score: {score}", True, BLACK)
    window.blit(score_text, (10, 10))

def main():
    global circle_position, score
    running = True
    while running:
        current_time = time.time()
        elapsed_time = current_time - start_time

        if elapsed_time > game_duration:
            running = False
            break

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_position = event.pos
                distance = ((mouse_position[0] - circle_position[0]) ** 2 +
                            (mouse_position[1] - circle_position[1]) ** 2) ** 0.5
                if distance <= circle_radius:
                    score += 1
                    circle_position = (
                        random.randint(circle_radius, WIDTH - circle_radius),
                        random.randint(circle_radius, HEIGHT - circle_radius)
                    )

        window.fill(WHITE)
        draw_circle(circle_position)
        draw_score(score)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
