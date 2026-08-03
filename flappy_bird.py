import pygame
import random


pygame.init()

#Display Window
screen = pygame.display.set_mode((600, 800))
pygame.display.set_caption("Flappy Bird")

#Score
font = pygame.font.Font("choppyorc/Font.ttf", 40)
textX = 10
textY = 10


def show_score(score_value, x, y):
    score = font.render("Score: " + str(score_value), True, (0, 0, 0))
    screen.blit(score, (x, y))

def main():
    running = True
    clock = pygame.time.Clock()
    game_state = "not started"
    pipe1 = Pipe()
    pipe2 = Pipe()
    score_value = 0

    while running:
        bg = pygame.image.load("flappy_bird/bg.png")
        screen.blit(bg, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and bird.state == "alive":
                    if game_state == "not started":
                        pipe1.x = 1000
                        game_state = "started"
                        bird.ay = 0.15
                    bird.jump()

        #Pipe
        screen.blit(pipe1.img, (pipe1.x, pipe1.y))
        screen.blit(pipe2.img, (pipe2.x, pipe2.y))
        if pipe1.x in range(248, 252):
            pipe2.x = 600
            pipe2.hole_y = random.randint(70, 255)
            score_value += 1
        screen.blit(pipe2.holeimg, (pipe2.hole_x, pipe2.hole_y))
        if pipe2.x in range(248, 252):
            pipe1.x = 600
            pipe1.hole_y = random.randint(70, 255)
            score_value += 1
        screen.blit(pipe1.holeimg, (pipe1.hole_x, pipe1.hole_y))
        pipe1_upperrect = pygame.Rect(pipe1.x, 0, 101, pipe1.hole_y + 48)
        pipe1_lowerrect = pygame.Rect(pipe1.x, pipe1.hole_y + 239, 101, 800)
        pipe2_upperrect = pygame.Rect(pipe2.x, 0, 101, pipe2.hole_y + 48)
        pipe2_lowerrect = pygame.Rect(pipe2.x, pipe2.hole_y + 239, 101, 800)
        # pygame.draw.rect(screen, (255, 0, 0), pipe1_upperrect)
        # pygame.draw.rect(screen, (255, 0, 0), pipe1_lowerrect) 
        # pygame.draw.rect(screen, (255, 0, 0), pipe2_upperrect)
        # pygame.draw.rect(screen, (255, 0, 0), pipe2_lowerrect)
        
        #Bird
        screen.blit(bird.img, (bird.x, bird.y))
        bird_rect = pygame.Rect(bird.x + 1, bird.y - 1, 68, 49)
        pygame.draw.rect(screen, (0, 255, 0), bird_rect)
        if bird_rect.clipline((0, 700), (600, 700)):
            game_state = "over"
            bird.state = "dead"
            bird.vy = 0
            bird.ay = 0
            pipe1.vx = 0
            pipe2.vx = 0
        if bird_rect.colliderect(pipe1_upperrect) or bird_rect.colliderect(pipe1_lowerrect) or bird_rect.colliderect(pipe2_upperrect) or bird_rect.colliderect(pipe2_lowerrect):
            bird.state = "dead"
            game_state = "over"
            pipe1.vx = 0
            pipe2.vx = 0
        

        print(bird.y)
        show_score(score_value, 60, 50)
        pipe1.hole_x = pipe1.x - 4
        pipe2.hole_x = pipe2.x - 4
        bird.y += bird.vy
        bird.vy += bird.ay
        pipe1.x += pipe1.vx
        pipe2.x += pipe2.vx
        pygame.display.update()
        clock.tick(120)

class Bird:
    def __init__(self):
        self.img = pygame.image.load("flappy_bird/bird.png")
        self.x = 229
        self.y = 359
        self.state = "alive"
        self.vy = 0
        self.ay = 0
    
    def jump(self):
        self.vy = -5.47
    
    def die(self):
        self.state = "dead"
bird = Bird()


class Pipe:
    def __init__(self):
        self.img = pygame.image.load("flappy_bird/pipe/pipe.png")
        self.holeimg = pygame.image.load("flappy_bird/pipe/pipe_hole.png")
        self.x = -1000
        self.y = 0
        self.vx = -1.5
        self.hole_y = 200
        self.hole_x = self.x - 4


if __name__ == "__main__":
    main()