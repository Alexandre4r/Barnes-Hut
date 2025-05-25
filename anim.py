import pygame
import sys
import update as updt

def sim(b_array, t):
    pygame.init()

    length = 2000
    window = pygame.display.set_mode((length, length))
    pygame.display.set_caption("BAHT")

    blanc = (255, 255, 255)

    pt_array = []
    for body in b_array:
        pt_array.append(pygame.Rect(length // 4 - 15, length // 4 - 15, 5, 5))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        t = updt.create_tree(b_array)
        updt.update_bodies(b_array, t)

        print(t.node)

        for i in range(len(pt_array)):
            pt_array[i].x = b_array[i].x
            pt_array[i].y = b_array[i].y
        window.fill((0, 0, 0))

        for i in range(len(pt_array)):
            pygame.draw.ellipse(window, blanc, pt_array[i])

        pygame.display.flip()

        pygame.time.Clock().tick(6000)