import pygame
import random

pygame.init()

#Display Window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Dino Game")

dinoimages = ["dino_game/dinos/dino1.png", "dino_game/dinos/dino2.png"]

#Score
font = pygame.font.Font("freesansbold.ttf", 32)
textX = 10
textY = 10


def show_score(score_value, x, y):
    score = font.render("Score: " + str(score_value), True, (0, 0, 0))
    screen.blit(score, (x, y))

def main():
    running = True
    i = 0
    score_value = 0
    cactus_state = "off screen"
    game_state = "playing"
    cactus_speed = -4
    clock = pygame.time.Clock()

    cactus1 = Cactus(33, 65, "dino_game/cacti/cactus1.png")
    cactus2 = Cactus(24, 50, "dino_game/cacti/cactus2.png")
    cactus3 = Cactus(49, 50, "dino_game/cacti/cactus3.png")
    cactus4 = Cactus(73, 50, "dino_game/cacti/cactus4.png")
    cactus5 = Cactus(101, 65, "dino_game/cacti/cactus5.png")
    cacti = [cactus1, cactus2, cactus3, cactus4, cactus5]
        
    while running:
        screen.fill((255, 255, 255))

        if dino.state == "on ground" and game_state == "playing":
            i += 0.07
            if i >= 2:
                i = 0
        if game_state == "playing":
            score_value += cactus_speed * -0.023
        dino_img = pygame.image.load(dinoimages[int(i)])
        screen.blit(dino_img, (dino.x, dino.y))
        

        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                running = False

            #Inputs
            if event.type == pygame.KEYDOWN and event.key in [pygame.K_SPACE, pygame.K_UP, pygame.K_w]:
                if game_state == "playing" and dino.state == "on ground":
                    dino.jump()
                if game_state == "dead":
                    cactus.reset()
                    dino.reset()
                    score_value = 0
                    cactus_speed = -4
                    cactus_state = "off screen"
                    game_state = "playing"


        #Cactus Logic
        if cactus_state == "off screen":
            cactus = random.choice(cacti)
            cactus_state = "on screen"
        if cactus.x <= 0 - cactus.width:
            cactus_state = "off screen"
            cactus.x = 800
            if cactus_speed > -8:
                cactus_speed += cactus_speed * 0.01
            print(cactus_speed)

        screen.blit(cactus.img, (cactus.x, cactus.y))
        cactus_rect = pygame.Rect(cactus.x, cactus.y, cactus.width, cactus.height)
        

        #Collisions
        dino_rect1 = pygame.Rect(dino.x + 32, dino.y, 23, 30)
        dino_rect2 = pygame.Rect(dino.x, dino.y + 20, 40, 20)
        dino_rect3 = pygame.Rect(dino.x + 10, dino.y + 40, 28, 20)
        if dino_rect3.clipline(((0, 450), (800, 450))):
            if dino.vy > 0:
                dino.vy = 0
                dino.y = 390
            dino.state = "on ground"
        if dino_rect1.colliderect(cactus_rect) or dino_rect2.colliderect(cactus_rect) or dino_rect3.colliderect(cactus_rect):
            cactus_speed = 0
            dino.vy = 0
            dino.ay = 0
            game_state = "dead"


        #pygame.draw.rect(screen, (0, 255, 0), dino_rect1)
        #pygame.draw.rect(screen, (0, 255, 0), dino_rect2)
        #pygame.draw.rect(screen, (0, 255, 0), dino_rect3)
        #pygame.draw.rect(screen, (255, 0, 0), cactus_rect)
        
        show_score(int(score_value), textX, textY)
        cactus.x += cactus_speed
        dino.y += dino.vy
        dino.vy += dino.ay  
        pygame.draw.line(screen, (0, 0, 0), (0, 450), (800, 450), 1)
        if dino.state == "on ground":
            pygame.draw.line(screen, (255, 255, 255), (93, 450), (121, 450), 1)
        pygame.display.update()
        clock.tick(120)

            
class Dino:
    #Dino height:60, width:55
    def __init__(self) -> None:
        self.x = 85.0
        self.y = 390.0
        self.vy = 0.0
        self.ay = 0.0
        self.state = "on ground"

    def jump(self):
        if self.state == "on ground":
            self.vy = -5.75
            self.ay = 0.15
            self.state = "jumping"
    
    def reset(self):
        self.x = 85.0
        self.y = 390.0
        self.vy = 0.0
        self.ay = 0.0
        self.state = "on ground"


class Cactus:
    def __init__(self, width, height, image):
        self.img = pygame.image.load(image)
        self.height = height
        self.width = width
        self.x = 800.0
        self.y = 450.0-self.height

    
    def reset(self):
        self.x = 800.0
        self.y = 450.0 - self.height
        self.vx = 0.5


if __name__ == "__main__":
    dino = Dino()
    main()
