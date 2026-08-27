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

    def key_handlling(self):
        if event.key == pygame.K_r:
            self.__init__(self.height, self.width)
        if event.key == pygame.K_1:
            self.__init__(1, 1)
        if event.key == pygame.K_2:
            self.__init__(2, 2)
        if event.key == pygame.K_3:
            self.__init__(3, 3)
        if event.key == pygame.K_4:
            self.__init__(4, 4)
        if event.key == pygame.K_5:
            self.__init__(5, 5)
        if event.key == pygame.K_6:
            self.__init__(6, 6)
        if event.key == pygame.K_7:
            self.__init__(7, 7)
        if event.key == pygame.K_8:
            self.__init__(8, 8)
        if event.key == pygame.K_9:
            self.__init__(9, 9)
        if event.key == pygame.K_0:
            self.__init__(10, 10)
        if event.key == pygame.K_MINUS:
            if self.height <= 1 or self.width <= 1:
                self.__init__(1, 1)
                return
            self.__init__(self.height - 1, self.width - 1)
        if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
            if self.height >= 20 or self.width >= 20:
                self.__init__(20, 20)
                return
            self.__init__(self.height + 1, self.width + 1)


board = Board(3, 3)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            board.key_handlling()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_position = pygame.mouse.get_pos()
            light_position = (int(mouse_position[0] // (WIDTH / board.width)), int(mouse_position[1] // (HEIGHT / board.height)))
            board.toggle(light_position[0], light_position[1])

    board.display()

    pygame.display.flip()

pygame.quit()