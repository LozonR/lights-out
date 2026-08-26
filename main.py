import pygame
from random import randint

#pygame setup
pygame.init()
WIDTH, HEIGHT = 384, 512
screen = pygame.display.set_mode((WIDTH, HEIGHT), vsync=1)
running = True

class Board:
    def __init__(self, height: int, width: int) -> None:
        self.height = height
        self.width = width
        self.state = [randint(0, 1) for _ in range(self.height*self.width)]

    def display(self) -> None:
        block_width, block_height = WIDTH/self.width, WIDTH/self.height
        border_size = 2
        pygame.draw.rect(screen, "black", pygame.Rect(0, HEIGHT - WIDTH, WIDTH, WIDTH))

        for row in range(self.height):
            for column in range(self.width):
                block_state = self.state[self.width*row + column]
                pygame.draw.rect(screen, "white" if block_state == 1 else "grey", pygame.Rect(int(column*block_width), HEIGHT - WIDTH + int(row*block_height + border_size), block_width - border_size, block_height - border_size))



board = Board(3, 3)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("grey")

    board.display()

    pygame.display.flip()

pygame.quit()
