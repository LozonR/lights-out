import pygame
from random import randint

#pygame setup
pygame.init()
WIDTH, HEIGHT = 384, 384
screen = pygame.display.set_mode((WIDTH, HEIGHT), vsync=1)
running = True

class Board:
    def __init__(self, height: int, width: int) -> None:
        self.height = height
        self.width = width
        self.state = [[randint(0, 1) for _ in range(self.width)] for _ in range(self.height)]

    def display(self) -> None:
        light_width, light_height = WIDTH/self.width, WIDTH/self.height
        border_size = 2
        pygame.draw.rect(screen, "black", pygame.Rect(0, HEIGHT - WIDTH, WIDTH, HEIGHT))

        for row in range(self.height):
            for column in range(self.width):
                light_state = self.state[row][column]
                pygame.draw.rect(screen, "white" if light_state == 1 else "grey", pygame.Rect(int(column*light_width), HEIGHT - WIDTH + int(row*light_height + border_size), light_width - border_size, light_height - border_size))

    def toggle(self, x: int, y: int) -> None:
        toggle_light_offsets = [(0, 0)]
        if x != 0:
            toggle_light_offsets.append((-1, 0))
        if x != self.width - 1:
            toggle_light_offsets.append((1, 0))
        if y != 0:
            toggle_light_offsets.append((0, -1))
        if y != self.height - 1:
            toggle_light_offsets.append((0, 1))

        for light in toggle_light_offsets:
            self.state[y + light[1]][x + light[0]] ^= 1



board = Board(3, 3)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                board = Board(board.height, board.width)
            if event.key == pygame.K_1:
                board = Board(1, 1)
            if event.key == pygame.K_2:
                board = Board(2, 2)
            if event.key == pygame.K_3:
                board = Board(3, 3)
            if event.key == pygame.K_4:
                board = Board(4, 4)
            if event.key == pygame.K_5:
                board = Board(5, 5)
            if event.key == pygame.K_6:
                board = Board(6, 6)
            if event.key == pygame.K_7:
                board = Board(7, 7)
            if event.key == pygame.K_8:
                board = Board(8, 8)
            if event.key == pygame.K_9:
                board = Board(9, 9)
            if event.key == pygame.K_0:
                board = Board(10, 10)

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_position = pygame.mouse.get_pos()
            light_position = (int(mouse_position[0] // (WIDTH / board.width)), int(mouse_position[1] // (HEIGHT / board.height)))
            board.toggle(light_position[0], light_position[1])

    screen.fill("grey")

    board.display()

    pygame.display.flip()

pygame.quit()
