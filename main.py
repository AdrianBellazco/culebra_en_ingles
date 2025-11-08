import pygame
import time
import random
import queue

pygame.init()

yellow = (255, 255, 102)
red = (213, 50, 80)

dis_width = 800
dis_height = 600
dis = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Snake Game con imágenes - by Adrian')

clock = pygame.time.Clock()
snake_block = 20
snake_speed = 15

font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

bg_image = pygame.image.load("Snake-Windows/RockBG.png").convert()
bg_image = pygame.transform.scale(bg_image, (dis_width, dis_height))

snake_img1 = pygame.image.load("Snake-Windows/1.png").convert_alpha()
snake_img1 = pygame.transform.scale(snake_img1, (snake_block, snake_block))

snake_img2 = pygame.image.load("Snake-Windows/2.png").convert_alpha()
snake_img2 = pygame.transform.scale(snake_img2, (snake_block, snake_block))

food_img = pygame.image.load("Snake-Windows/apple.png").convert_alpha()
food_img = pygame.transform.scale(food_img, (snake_block, snake_block))

def Your_score(score):
    value = score_font.render("Score: " + str(score), True, yellow)
    dis.blit(value, [10, 10])

def our_snake(snake_list):
    """Dibuja la serpiente alternando entre las dos imágenes"""
    for i, pos in enumerate(snake_list):
        # Alterna entre 1.png y 2.png para cada segmento
        if i % 2 == 0:
            dis.blit(snake_img1, (pos[0], pos[1]))
        else:
            dis.blit(snake_img2, (pos[0], pos[1]))

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [dis_width / 6, dis_height / 3])

def gameLoop():
    game_over = False
    game_close = False

    x1 = dis_width / 2
    y1 = dis_height / 2
    x1_change = 0
    y1_change = 0

    q = queue.Queue()
    compass = {
        "up": [0, -snake_block],
        "down": [0, snake_block],
        "left": [-snake_block, 0],
        "right": [snake_block, 0]
    }
    direction = "right"

    foodx = round(random.randrange(0, dis_width - snake_block) / 20.0) * 20.0
    foody = round(random.randrange(0, dis_height - snake_block) / 20.0) * 20.0

    snake_List = []
    Length_of_snake = 1

    while not game_over:
        while game_close:
            dis.blit(bg_image, (0, 0))
            message("You Lost! Press C-Play Again or Q-Quit", red)
            Your_score(Length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    elif event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    q.put("left")
                elif event.key == pygame.K_RIGHT:
                    q.put("right")
                elif event.key == pygame.K_UP:
                    q.put("up")
                elif event.key == pygame.K_DOWN:
                    q.put("down")

        if not q.empty():
            next_move = q.get()
            if (direction == "up" and next_move != "down") or \
               (direction == "down" and next_move != "up") or \
               (direction == "left" and next_move != "right") or \
               (direction == "right" and next_move != "left"):
                direction = next_move

        x1_change, y1_change = compass[direction]
        x1 += x1_change
        y1 += y1_change

        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
            game_close = True

        dis.blit(bg_image, (0, 0))
        dis.blit(food_img, (foodx, foody))

        snake_Head = [x1, y1]
        snake_List.append(snake_Head)
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        our_snake(snake_List)
        Your_score(Length_of_snake - 1)
        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, dis_width - snake_block) / 20.0) * 20.0
            foody = round(random.randrange(0, dis_height - snake_block) / 20.0) * 20.0
            Length_of_snake += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

gameLoop()
