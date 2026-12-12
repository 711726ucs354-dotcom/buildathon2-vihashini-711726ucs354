"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""


import pygame
import random

pygame.init()

WIDTH = 600
HEIGHT = 400
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

GREEN = (0, 200, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

def reset_game():
    snake = [(300, 200), (280, 200), (260, 200)]
    direction = (CELL, 0)
    food = (
        random.randrange(0, WIDTH, CELL),
        random.randrange(0, HEIGHT, CELL)
    )
    return snake, direction, food, 0

snake, direction, food, score = reset_game()

game_over = False
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_SPACE:
                snake, direction, food, score = reset_game()
                game_over = False

            elif not game_over:
                if event.key == pygame.K_UP and direction != (0, CELL):
                    direction = (0, -CELL)

                elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                    direction = (0, CELL)

                elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                    direction = (-CELL, 0)

                elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                    direction = (CELL, 0)

    if not game_over:
        # Move snake
        head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        snake.insert(0, head)

        # Eat food
        if head == food:
            score += 1
            food = (
                random.randrange(0, WIDTH, CELL),
                random.randrange(0, HEIGHT, CELL)
            )
        else:
            snake.pop()

        # Check collision
        if (
            head[0] < 0 or head[0] >= WIDTH or
            head[1] < 0 or head[1] >= HEIGHT or
            head in snake[1:]
        ):
            game_over = True

    screen.fill(BLACK)

    if not game_over:
        # Draw snake
        for part in snake:
            pygame.draw.rect(
                screen, GREEN,
                (part[0], part[1], CELL, CELL)
            )

        # Draw food
        pygame.draw.rect(
            screen, RED,
            (food[0], food[1], CELL, CELL)
        )

        text = font.render("Score: " + str(score), True, WHITE)
        screen.blit(text, (10, 10))

    else:
        text = font.render("GAME OVER!", True, RED)
        restart = font.render("Press SPACE to Restart", True, WHITE)

        screen.blit(text, (220, 150))
        screen.blit(restart, (150, 200))

    pygame.display.update()
    clock.tick(10)

pygame.quit()

