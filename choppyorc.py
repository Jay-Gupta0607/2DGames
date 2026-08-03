import pygame
import math

pygame.init()

#Display Window
screen = pygame.display.set_mode((1147, 647))
pygame.display.set_caption("Choppy Orc")
icon = pygame.image.load("choppyorc/player/player2.png")
pygame.display.set_icon(icon)
font = pygame.font.Font("choppyorc/Font.ttf", 33)


def main():
    running = True
    clock = pygame.time.Clock()
    t = 0
    i = 0
    level = 0
    ghosts_active = True
    level_t = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    forcefullyflipaxebecauseidkwhatiswrongandidontwanttofixit = False
    moving_left = False
    moving_right = False
    backgrounds = ["choppyorc/bg/bg0.png", "choppyorc/bg/bg1.png", "choppyorc/bg/bg2.png", 
                   "choppyorc/bg/bg3.png", "choppyorc/bg/bg4.png", "choppyorc/bg/bg5.png",
                   "choppyorc/bg/bg6.png", "choppyorc/bg/bg7.png", "choppyorc/bg/bg8.png"]
    level_win_requirement = [2, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 1, 1, 1]
    open_chests_list = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    player_starting_positions = [(118, 512), (118, 512), (118, 512), (118, 512), (290, 512), 
                                 (319, 512), (118, 512), (319, 512), (90, 512)]

    flines, clines, llines, llines_nostick, rlines, rlines_nostick = new_func()

    #Fires
    fires = []
    fires.append([])
    fires[0].append(Fire("choppyorc/fire/fire_0_0.png", x = 430, y = 566, width = 143))
    fires.append([])
    fires[1].append(Fire("choppyorc/fire/fire_1_0.png", x = 659, y = 451, width = 143))
    fires.append([])
    fires[2].append(Fire("choppyorc/fire/fire_2_0.png", x = 401, y = 394, width = 201))
    fires.append([])
    fires[3].append(Fire("choppyorc/fire/fire_3_0.png", x = 373, y = 566, width = 315))
    fires.append([])
    fires[4].append(Fire("choppyorc/fire/fire_4_0.png", x = 373, y = 566, width = 344))
    fires[4].append(Fire("choppyorc/fire/fire_4_1.png", x = 730, y = 394, width = 86))
    fires.append([])
    fires[5].append(Fire("choppyorc/fire/fire_5_0.png", x = 688, y = 394, width = 54))
    fires.append([])
    fires[6].append(Fire("choppyorc/fire/fire_6_0.png", x = 373, y = 566, width = 312))
    fires.append([])
    fires[7].append(Fire("choppyorc/fire/fire_7_0.png", x = 430, y = 566, width = 143))
    fires.append([])
    fires[8].append(Fire("choppyorc/fire/fire_8_0.png", x = 287, y = 566, width = 143))

    #Chests
    chests = []
    chests.append([])
    chests[0].append(Chest(344, 265))
    chests[0].append(Chest(917, 322))
    chests.append([])
    chests[1].append(Chest(946, 208))
    chests.append([])
    chests[2].append(Chest(975, 523))
    chests.append([])
    chests[3].append(Chest(229, 179))
    chests[3].append(Chest(889, 523))
    chests.append([])
    chests[4].append(Chest(946, 380))
    chests.append([])
    chests[5].append(Chest(258, 265))
    chests[5].append(Chest(975, 236))
    chests.append([])
    chests[6].append(Chest(946, 380))
    chests[6].append(Chest(975, 523))
    chests.append([])
    chests[7].append(Chest(917, 322))
    chests.append([])
    chests[8].append(Chest(344, 294))
    chests[8].append(Chest(975, 351))

    #Spikes
    spikes = []
    spikes.append([])
    spikes.append([])
    spikes.append([])
    spikes.append([])
    spikes[3].append(Spike("choppyorc/spike/spike_3_0.png", x = 204, y = 287, width = 47))
    spikes[3].append(Spike("choppyorc/spike/spike_3_1.png", x = 384, y = 86, width = 218))
    spikes.append([])
    spikes[4].append(Spike("choppyorc/spike/spike_4_0.png", x = 491, y = 115, width = 219))
    spikes.append([])
    spikes[5].append(Spike("choppyorc/spike/spike_5_0.png", x = 183, y = 373, width = 104))
    spikes.append([])
    spikes[6].append(Spike("choppyorc/spike/spike_6_0.png", x = 376, y = 86, width = 104))
    spikes[6].append(Spike("choppyorc/spike/spike_6_1.png", x = 606, y = 86, width = 46))
    spikes.append([])
    spikes.append([])
    spikes[8].append(Spike("choppyorc/spike/spike_8_0.png", x = 613, y = 86, width = 276))

    #Bats
    bats = []
    bats.append([])
    bats.append([])
    bats.append([])
    bats.append([])
    bats.append([])
    bats.append([])
    bats[5].append(Bat(xo = 487, y = 265, a = 143, t = 8, δ = 0))
    bats[5].append(Bat(xo = 688, y = 523, a = 107, t = 6, δ = 0))
    bats.append([])
    bats[6].append(Bat(xo = 374, y = 160, a = 36, t = 4, δ = 0))
    bats[6].append(Bat(xo = 859, y = 370, a = 65, t = 6, δ = 3 * math.pi / 2))
    bats.append([])
    bats.append([])
    bats[8].append(Bat(xo = 919, y = 516, a = 73, t = 4, δ = 0))

    #Ghosts
    ghosts = []
    ghosts.append([])
    ghosts.append([])
    ghosts.append([])
    ghosts.append([])
    ghosts.append([])
    ghosts.append([])
    ghosts.append([])
    ghosts.append([])
    ghosts[7].append(Ghost(x = 470, yo = 456, a = 13, t = 2, δ = 0))
    ghosts.append([])
    ghosts[8].append(Ghost(x = 415, yo = 460, a = 15, t = 2, δ = 0))
    
    #Ghost Sticks
    ghost_sticks = []
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = -50, y = -50))
    ghost_sticks.append(Ghost_Stick(x = 477, y = 265))
    ghost_sticks.append(Ghost_Stick(x = 591, y = 523))

    #Game Loop
    while running:
        bg = pygame.image.load(backgrounds[level])
        timer = font.render(str(round(t, 2)), True, (142, 135, 37))
        screen.blit(bg, (0, 0))
        for chest in chests[level]:
            screen.blit(chest.img, (chest.x, chest.y))
        for spike in spikes[level]:
            screen.blit(spike.img, (spike.x, spike.y))
        for ghost in ghosts[level]:
            screen.blit(ghost.img, (ghost.x, ghost.y))
        screen.blit(player.img, (player.x, player.y))
        screen.blit(timer, (148, 21))
        for fire in fires[level]:
            screen.blit(fire.img, (fire.x, fire.y))
        for bat in bats[level]:
            if bat.state == "alive":
                screen.blit(bat.img, (bat.x, bat.y))
        screen.blit(axe.img, (axe.x, axe.y))
        screen.blit(ghost_sticks[level].img, (ghost_sticks[level].x, ghost_sticks[level].y))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            #Inputs
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a and player.state != "dead":
                    moving_left = True
                    if player.looking == "right":
                        player.img = pygame.transform.flip(player.img, True, False)
                        player.looking = "left"
                if event.key == pygame.K_d and player.state != "dead":
                    moving_right = True
                    if player.looking == "left":
                        player.img = pygame.transform.flip(player.img, True, False)
                        player.looking = "right"
                if event.key == pygame.K_w and player.state == "on ground":
                    player.jump()
                if event.key == pygame.K_SPACE:
                    if axe.state == "with player":
                        axe.throw()
                    if axe.state == "on wall":
                        axe.callback()
                if event.key == pygame.K_o:
                    axe.reset()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a and player.vx <= 0:
                    player.vx = 0
                    moving_left = False
                if event.key == pygame.K_d and player.vx >= 0:
                    player.vx = 0
                    moving_right = False
            
        if moving_right:
            player.vx = 4.588
        if moving_left:
            player.vx = -4.588

        #Axe Logic
        axe_rect1 = pygame.Rect(axe.x, axe.y, 36, 61)
        axe_rect2 = pygame.Rect(axe.x, axe.y, 61, 37)
        axe_rect3 = pygame.Rect(axe.x, axe.y, 61 + abs(player.vx) * 15, 60 + abs(player.vy) * 15)
        if axe.state == "with player":
            axe_rect = axe_rect1
            axe.looking = player.looking
            axe.ax = 0
            axe.ay = 0
            axe.vx = 0
            axe.vy = 0
            if axe.looking == "right":
                axe.x = player.x - 8
            else:
                axe.x = player.x + 14
            axe.y = player.y + 2
        if axe.looking_temp != axe.looking:
            axe.img = pygame.transform.flip(axe.img, True, False)
            axe.looking_temp = axe.looking
        if axe.state == "in air":
            axe_rect = axe_rect2
            i += 0.22
            if i > 1:
                axe.img = pygame.transform.rotate(axe.img, 90)
                i = 0.0
        if axe.state == "returning":
            axe_rect = axe_rect3
        #pygame.draw.rect(screen, (0, 255, 255), axe_rect)
        
        #Line Collision detection
        player_rect = pygame.Rect(player.x, player.y + 2, 47, 61)
        #pygame.draw.rect(screen, (0, 255, 255), player_rect)
        for lines in [flines[level], clines[level], llines[level], rlines[level], 
                      llines_nostick[level], rlines_nostick[level]]:
            for line in lines:
                pygame.draw.line(screen, line.colour, line.start, line.end, 5)
                if player_rect.clipline((line.start, line.end)):
                    line.player_collision()
        
        #Axe Collision
        if player_rect.colliderect(axe_rect):
            if axe.state == "returning":
                axe.state = "with player"
                axe.img = pygame.image.load("choppyorc/axe/axe_with_player.png")
                if forcefullyflipaxebecauseidkwhatiswrongandidontwanttofixit:
                    axe.img = pygame.transform.flip(axe.img, True, False)
                    forcefullyflipaxebecauseidkwhatiswrongandidontwanttofixit = False
            if axe.state == "on wall" and player.vy > 0:
                player.vy = -11.46
                player.y = axe.y - 30
        for lines in [flines[level], clines[level], llines[level], rlines[level]]:
            for line in lines:
                if axe_rect.clipline((line.start, line.end)) and axe.state == "in air":
                    if line.start[0] == line.end[0]:
                        axe.vx = 0
                        axe.state = "on wall"
                        if axe.looking == "right":
                            axe.x = line.start[0] - 48
                            axe.img = pygame.image.load("choppyorc/axe/axe_on_wall_right.png")
                        else:
                            axe.x = line.start[0] - 10
                            axe.img = pygame.image.load("choppyorc/axe/axe_on_wall_left.png")
                            forcefullyflipaxebecauseidkwhatiswrongandidontwanttofixit = True
        for lines in [llines_nostick[level], rlines_nostick[level]]:
            for line in lines:
                if axe_rect.clipline((line.start, line.end)) and axe.state == "in air":
                    axe.callback()
                    if axe.looking == "left":
                        forcefullyflipaxebecauseidkwhatiswrongandidontwanttofixit = True
    
        if axe.state == "returning":
            i += 0.22
            if i > 1:
                axe.img = pygame.transform.rotate(axe.img, 90)
                i = 0.0
            sx = player.x - axe.x
            sy = player.y - axe.y
            if abs(sx) >= abs(sy):
                axe.ax = signum(sx) * 1.905
                axe.ay = abs(sy / sx) * abs(axe.ax) * signum(sy)
            else:
                axe.ay = signum(sy) * 1.905
                axe.ax = abs(sx / sy) * abs(axe.ay) * signum(sx)
        
        #Fire Collision
        for fire in fires[level]:
            fire_rect = pygame.Rect(fire.x + 5, fire.y + 12, fire.width - 10, fire.height - 12)
            #pygame.draw.rect(screen, (255, 0, 0), fire_rect)
            if player_rect.colliderect(fire_rect):
                player.die()
                player.x = player_starting_positions[level][0]
                player.y = player_starting_positions[level][1]
                if level == 0:
                    t = 0
                level_t[level] = 0
                axe.reset()
                open_chests_list[level] = 0
                for bat in bats[level]:
                    bat.state = "alive"
                for ghost in ghosts[level]:
                    ghosts_active = True
                for chest in chests[level]:
                    chest.reset()
        
        #Spike Collision
        for spike in spikes[level]:
            spike_rect = pygame.Rect(spike.x + 5 , spike.y, spike.width - 10, spike.height - 6)
            #pygame.draw.rect(screen, (255, 0, 0), spike_rect)
            if player_rect.colliderect(spike_rect):
                player.die()
                player.x = player_starting_positions[level][0]
                player.y = player_starting_positions[level][1]
                if level == 0:
                    t = 0
                level_t[level] = 0
                axe.reset()
                open_chests_list[level] = 0
                for bat in bats[level]:
                    bat.state = "alive"
                for ghost in ghosts[level]:
                    ghosts_active = True
                for chest in chests[level]:
                    chest.reset()
        
        #Chest Collision
        for chest in chests[level]:
            chest_rect = pygame.Rect(chest.x, chest.y, 58, 51)
            #pygame.draw.rect(screen, (0, 255, 0), chest_rect)
            if player_rect.colliderect(chest_rect) and chest.state == "closed":
                chest.open()
                open_chests_list[level] += 1
        
        #Bat Collisions
        for bat in bats[level]:
            if bat.state == "alive":
                bat_rect = pygame.Rect(bat.x, bat.y, 58, 33)
                #pygame.draw.rect(screen, (255, 0, 0), bat_rect)
                if player_rect.colliderect(bat_rect):
                    player.die()
                    player.x = player_starting_positions[level][0]
                    player.y = player_starting_positions[level][1]
                    if level == 0:
                        t = 0
                    level_t[level] = 0
                    axe.reset()
                    open_chests_list[level] = 0
                    for bat in bats[level]:
                        bat.state = "alive"
                    for ghost in ghosts[level]:
                        ghosts_active = True
                    for chest in chests[level]:
                        chest.reset()
                if axe_rect.colliderect(bat_rect) and axe.state in ["in air", "returning"] and bat.state == "alive":
                    bat.die()
            
        #Ghost Collisions
        for ghost in ghosts[level]:
            if ghosts_active:
                ghost_rect = pygame.Rect(ghost.x, ghost.y, 36, 57)
                #pygame.draw.rect(screen, (255, 0, 0), ghost_rect)
                if player_rect.colliderect(ghost_rect):
                    player.die()
                    player.x = player_starting_positions[level][0]
                    player.y = player_starting_positions[level][1]
                    if level == 0:
                        t = 0
                    level_t[level] = 0
                    axe.reset()
                    open_chests_list[level] = 0
                    for bat in bats[level]:
                        bat.state = "alive"
                    for ghost in ghosts[level]:
                        ghosts_active = True
                    for chest in chests[level]:
                        chest.reset()
        
        #Ghost Stick Collision
        ghost_stick_rect = pygame.Rect(ghost_sticks[level].x, ghost_sticks[level].y, 21, 54)
        #pygame.draw.rect(screen, (0, 0, 255), ghost_stick_rect)
        if axe_rect.colliderect(ghost_stick_rect) and axe.state == "in air":
            ghosts_active = False
            axe.vx = 0
            axe.state = "on wall"
            if axe.looking == "right":
                axe.x = ghost_sticks[level].x - 39
                axe.y = ghost_sticks[level].y - 20
                axe.img = pygame.image.load("choppyorc/axe/axe_on_wall_right.png")
            else:
                axe.x = ghost_sticks[level].x
                axe.y = ghost_sticks[level].y - 20
                axe.img = pygame.image.load("choppyorc/axe/axe_on_wall_left.png")
                forcefullyflipaxebecauseidkwhatiswrongandidontwanttofixit = True
        elif axe.state != "on wall":
            ghosts_active = True

        if player.state == "dead":
            moving_left = False
            moving_right = False

        if open_chests_list[level] == level_win_requirement[level]:
            level += 1
            player.x = player_starting_positions[level][0]
            player.y = player_starting_positions[level][1]
            axe.reset()
        
        for bat in bats[level]:
            bat.x = bat.xo + bat.a*math.sin(bat.ω*level_t[level] + bat.δ)
            bat.vx =  bat.a*bat.ω*math.cos(bat.ω*level_t[level] + bat.δ)
            if bat.vx > 0:
                bat.img = pygame.image.load("choppyorc/bat/bat_right.png")
            elif bat.vx < 0:
                bat.img = pygame.image.load("choppyorc/bat/bat_left.png")
        
        for ghost in ghosts[level]:
            ghost.y = ghost.yo + ghost.a*math.sin(ghost.ω*level_t[level] + ghost.δ)
            ghost.vy =  ghost.a*ghost.ω*math.cos(ghost.ω*level_t[level] + ghost.δ)
            if ghosts_active == True:
                ghost.img = pygame.image.load("choppyorc/ghost/ghost_active.png")
            else:
                ghost.img = pygame.image.load("choppyorc/ghost/ghost_passive.png")

        player.x += player.vx
        player.y += player.vy
        player.vy += player.ay
        axe.x += axe.vx
        axe.y += axe.vy
        axe.vx += axe.ax
        axe.vy += axe.ay
        t += 1 / 60
        level_t[level] += 1 / 60
        pygame.display.update()
        clock.tick(60)
        print(level_t[level])

def new_func():
    #Colliding lines
    #Change the lines by 6
    flines = []
    flines.append([])
    flines[0].append(FLine((64, 575), (421, 575)))
    flines[0].append(FLine((265, 316), (624, 316)))
    flines[0].append(FLine((723, 373), (1083, 373)))
    flines[0].append(FLine((580, 575), (710, 575)))
    flines.append([])
    flines[1].append(FLine((63, 573), (539, 573)))
    flines[1].append(FLine((551, 459), (653, 459)))
    flines[1].append(FLine((809, 258), (1083, 258)))
    flines.append([])
    flines[2].append(FLine((63, 573), (195, 573)))
    flines[2].append(FLine((321, 573), (682, 573)))
    flines[2].append(FLine((809, 573), (1083, 573)))
    flines[2].append(FLine((207, 172), (309, 172)))
    flines[2].append(FLine((694, 229), (797, 229)))
    flines.append([])
    flines[3].append(FLine((63, 573), (252, 573)))
    flines[3].append(FLine((694, 573), (1083, 573)))
    flines[3].append(FLine((207, 229), (367, 229)))
    flines.append([])
    flines[4].append(FLine((235, 573), (367, 573)))
    flines[4].append(FLine((178, 516), (223, 516)))
    flines[4].append(FLine((121, 459), (166, 459)))
    flines[4].append(FLine((62, 401), (109, 401)))
    flines[4].append(FLine((264, 344), (424, 344)))
    flines[4].append(FLine((809, 430), (1083, 430)))
    flines.append([])
    flines[5].append(FLine((63, 573), (1083, 573)))
    flines[5].append(FLine((178, 315), (682, 315)))
    flines[5].append(FLine((895, 287), (1083, 287)))
    flines[5].append(FLine((751, 430), (797, 430)))
    flines.append([])
    flines[6].append(FLine((63, 573), (252, 573)))
    flines[6].append(FLine((264, 229), (367, 229)))
    flines[6].append(FLine((694, 287), (997, 287)))
    flines[6].append(FLine((866, 430), (1083, 430)))
    flines[6].append(FLine((751, 573), (1083, 573)))
    flines.append([])
    flines[7].append(FLine((63, 573), (424, 573)))
    flines[7].append(FLine((579, 573), (711, 573)))
    flines[7].append(FLine((264, 315), (539, 315)))
    flines[7].append(FLine((723, 373), (1083, 373)))
    flines.append([])
    flines[8].append(FLine((63, 573), (281, 573)))
    flines[8].append(FLine((436, 573), (1083, 573)))
    flines[8].append(FLine((63, 344), (453, 344)))

    clines = []
    clines.append([])
    clines[0].append(CLine((236, 86), (911, 86)))
    clines[0].append(CLine((924, 201), (1083, 201)))
    clines[0].append(CLine((64, 201), (223, 201)))
    clines[0].append(CLine((265, 403), (624, 403)))
    clines.append([])
    clines[1].append(CLine((63, 86), (1083, 86)))
    clines.append([])
    clines[2].append(CLine((63, 86), (911, 86)))
    clines[2].append(CLine((923, 201), (1083, 201)))
    clines[2].append(CLine((407, 487), (596, 487)))
    clines.append([])
    clines[3].append(CLine((63, 86), (911, 86)))
    clines[3].append(CLine((923, 201), (1083, 201)))
    clines.append([])
    clines[4].append(CLine((264, 430), (424, 430)))
    clines[4].append(CLine((62, 201), (223, 201)))
    clines[4].append(CLine((235, 86), (481, 86)))
    clines[4].append(CLine((723, 86), (911, 86)))
    clines[4].append(CLine((923, 201), (1083, 201)))
    clines.append([])
    clines[5].append(CLine((293, 487), (797, 487)))
    clines[5].append(CLine((895, 344), (1083, 344)))
    clines[5].append(CLine((63, 86), (1083, 86)))
    clines.append([])
    clines[6].append(CLine((63, 86), (481, 86)))
    clines[6].append(CLine((493, 201), (596, 201)))
    clines[6].append(CLine((608, 86), (1082, 86)))
    clines[6].append(CLine((751, 344), (997, 344)))
    clines[6].append(CLine((866, 487), (1083, 487)))
    clines.append([])
    clines[7].append(CLine((235, 86), (539, 86)))
    clines[7].append(CLine((63, 201), (223, 201)))
    clines[7].append(CLine((264, 430), (625, 430)))
    clines[7].append(CLine((637, 201), (1083, 201)))
    clines.append([])
    clines[8].append(CLine((63, 430), (453, 430)))
    clines[8].append(CLine((63, 86), (883, 86)))
    clines[8].append(CLine((982, 86), (1083, 86)))
    clines[8].append(CLine((895, 459), (1026, 459)))

    llines = []
    llines.append([])
    llines[0].append(LLine((57, 569), (57, 207)))
    llines[0].append(LLine((229, 92), (229, 194)))
    llines[0].append(LLine((631, 322), (631, 396)))
    llines.append([])
    llines[1].append(LLine((57, 92), (57, 567)))
    llines.append([])
    llines[2].append(LLine((57, 92), (57, 567)))
    llines[2].append(LLine((315, 178), (315, 567)))
    llines[2].append(LLine((803, 235), (803, 567)))
    llines[2].append(LLine((602, 436), (602, 481)))
    llines.append([])
    llines[3].append(LLine((57, 92), (57, 567)))
    llines[3].append(LLine((373, 235), (373, 567)))
    llines.append([])
    llines[4].append(LLine((229, 522), (229, 567)))
    llines[4].append(LLine((172, 465), (172, 510)))
    llines[4].append(LLine((115, 407), (115, 453)))
    llines[4].append(LLine((56, 207), (56, 395)))
    llines[4].append(LLine((229, 92), (229, 195)))
    llines[4].append(LLine((430, 350), (430, 424)))
    llines[4].append(LLine((717, 92), (717, 109)))
    llines.append([])
    llines[5].append(LLine((803, 436), (803, 481)))
    llines[5].append(LLine((688, 321), (688, 424)))
    llines.append([])
    llines[6].append(LLine((57, 92), (57, 373)))
    llines[6].append(LLine((373, 459), (373, 567)))
    llines[6].append(LLine((1003, 293), (1003, 338)))
    llines.append([])
    llines[7].append(LLine((57, 207), (57, 567)))
    llines[7].append(LLine((631, 201), (631, 430)))
    llines[7].append(LLine((229, 92), (229, 195)))
    llines.append([])
    llines[8].append(LLine((57, 92), (57, 338)))
    llines[8].append(LLine((57, 436), (57, 567)))
    llines[8].append(LLine((975, 92), (975, 395)))
    llines[8].append(LLine((1032, 407), (1032, 453)))

    llines_nostick = []
    llines_nostick.append([])
    llines_nostick.append([])
    llines_nostick.append([])
    llines_nostick.append([])
    llines_nostick.append([])
    llines_nostick.append([])
    llines_nostick[5].append(LLine_NoStick((57, 92), (57, 567)))
    llines_nostick.append([])
    llines_nostick[6].append(LLine_NoStick((57, 373), (57, 567)))
    llines_nostick[6].append(LLine_NoStick((373, 235), (373, 459)))
    llines_nostick[6].append(LLine_NoStick((745, 350), (745, 567)))
    llines_nostick[6].append(LLine_NoStick((602, 92), (602, 195)))
    llines_nostick.append([])
    llines_nostick.append([])
    llines_nostick[8].append(LLine_NoStick((459, 350), (459, 424)))

    rlines = []
    rlines.append([])
    rlines[0].append(RLine((259, 322), (259, 396)))
    rlines[0].append(RLine((918, 92), (918, 194)))
    rlines[0].append(RLine((716, 379), (716, 569)))
    rlines[0].append(RLine((1090, 207), (1090, 367)))
    rlines.append([])
    rlines[1].append(RLine((545, 465), (545, 577)))
    rlines[1].append(RLine((803, 264), (803, 453)))
    rlines[1].append(RLine((1089, 92), (1089, 252)))
    rlines.append([])
    rlines[2].append(RLine((201, 178), (201, 567)))
    rlines[2].append(RLine((688, 235), (688, 567)))
    rlines[2].append(RLine((1089, 207), (1089, 567)))
    rlines[2].append(RLine((917, 92), (917, 195)))
    rlines[2].append(RLine((401, 436), (401, 481)))
    rlines.append([])
    rlines[3].append(RLine((1089, 207), (1089, 567)))
    rlines[3].append(RLine((917, 92), (917, 195)))
    rlines[3].append(RLine((258, 293), (258, 567)))
    rlines[3].append(RLine((201, 235), (201, 281)))
    rlines.append([])
    rlines[4].append(RLine((258, 350), (258, 424)))
    rlines[4].append(RLine((487, 92), (487, 109)))
    rlines[4].append(RLine((917, 92), (917, 195)))
    rlines[4].append(RLine((1089, 207), (1089, 195)))
    rlines[4].append(RLine((717, 436), (717, 560)))
    rlines.append([])
    rlines[5].append(RLine((1089, 92), (1089, 281)))
    rlines[5].append(RLine((172, 321), (172, 367)))
    rlines[5].append(RLine((287, 379), (287, 481)))
    rlines[5].append(RLine((889, 293), (889, 338)))
    rlines.append([])
    rlines[6].append(RLine((258, 459), (258, 567)))
    rlines[6].append(RLine((688, 293), (688, 566)))
    rlines[6].append(RLine((1089, 92), (1089, 424)))
    rlines[6].append(RLine((860, 436), (860, 481)))
    rlines[6].append(RLine((1089, 493), (1089, 567)))
    rlines.append([])
    rlines[7].append(RLine((258, 321), (258, 424)))
    rlines[7].append(RLine((545, 92), (545, 309)))
    rlines[7].append(RLine((1089, 207), (1089, 367)))
    rlines[7].append(RLine((717, 379), (717, 567)))
    rlines.append([])
    rlines[8].append(RLine((889, 92), (889, 453)))
    rlines[8].append(RLine((1089, 92), (1089, 567)))

    rlines_nostick = []
    rlines_nostick.append([])
    rlines_nostick.append([])
    rlines_nostick.append([])
    rlines_nostick.append([])
    rlines_nostick.append([])
    rlines_nostick.append([])
    rlines_nostick[5].append(RLine_NoStick((1089, 344), (1089, 573)))
    rlines_nostick.append([])
    rlines_nostick[6].append(RLine_NoStick((258, 235), (258, 459)))
    rlines_nostick[6].append(RLine_NoStick((487, 86), (487, 195)))
    rlines_nostick.append([])
    rlines_nostick.append([])
    return flines,clines,llines,llines_nostick,rlines,rlines_nostick


class Player:
    #Player states: "on ground", "jumping", "dead"
    def __init__(self) -> None:
        self.img = pygame.image.load("choppyorc/player/player2.png")
        self.x = 118.0
        self.y = 510.0
        self.vx = 0.0
        self.vy = 0.0
        self.ay = 0.32
        self.state = "on ground"
        self.looking = "right"

    def jump(self):
        if self.state == "on ground":
            self.vy = -7.7
            self.state = "jumping"

    def reset(self):
        self.img = pygame.image.load("choppyorc/player/player2.png")
        self.vx = 0.0
        self.vy = 0.0
        self.ay = 0.32
        self.state = "on ground"
        self.looking = "right"
    
    def die(self):
        self.ay = 0
        self.vy = 0
        self.vx = 0
        self.state = "dead"
        #sleep(1.2)
        self.reset()
player = Player()


class Axe:
    #Axe states: "with player", "in air", "on wall", "returning"
    def __init__(self):
        self.img = pygame.image.load("choppyorc/axe/axe_with_player.png")
        self.x = 86.2
        self.y = 402.0
        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.ay = 0.0
        self.state = "with player"
        self.looking = "right"
        self.looking_temp = "right"
    
    def throw(self):
        self.state = "in air"
        self.y += 10
        if self.looking == "right":
            self.img = pygame.image.load("choppyorc/axe/axe_in_air_right.png")
            self.vx = 11.24
        else:
            self.img = pygame.image.load("choppyorc/axe/axe_in_air_left.png")
            self.vx = -11.24
    
    def callback(self):
        axe.state = "returning"
        if axe.looking == "right":
            axe.img = pygame.image.load("choppyorc/axe/axe_in_air_right.png")
        else:
            axe.img = pygame.image.load("choppyorc/axe/axe_in_air_left.png")
    
    def reset(self):
        self.img = pygame.image.load("choppyorc/axe/axe_with_player.png")
        self.x = 86.2
        self.y = 402.0
        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.ay = 0.0
        self.state = "with player"
        self.looking = "right"
        self.looking_temp = "right"
axe = Axe()


class Fire:
    def __init__(self, img, x, y, width):
        self.img = pygame.image.load(img)
        self.x = x
        self.y = y
        self.height = 36
        self.width = width


class Spike:
    def __init__(self, img, x, y, width):
        self.img = pygame.image.load(img)
        self.x = x
        self.y = y
        self.height = 36
        self.width = width


class Bat:
    def __init__(self, xo, y, a, t, δ):
        self.xo = xo
        self.x = xo
        self.y = y
        self.a = a
        self.t = t
        self.δ = δ
        self.ω = (2 * math.pi) / t
        self.img = pygame.image.load("choppyorc/bat/bat_right.png")
        self.state = "alive"
        self.vx = 0
    
    def die(self):
        self.state = "die"


class Ghost:
    def __init__(self, x, yo, a, t, δ):
        self.yo = yo
        self.y = yo
        self.x = x
        self.a = a
        self.t = t
        self.δ = δ
        self.ω = (2 * math.pi) / t
        self.img = pygame.image.load("choppyorc/ghost/ghost_active.png")
        self.state = "active"
        self.vy = 0

class Ghost_Stick:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.img = pygame.image.load("choppyorc/ghost/ghost_stick.png")


class Chest:
    def __init__(self, x, y):
        self.img = pygame.image.load("choppyorc/chest/chest_closed.png")
        self.x = x
        self.y = y
        self.state = "closed"
    
    def open(self):
        self.img = pygame.image.load("choppyorc/chest/chest_open.png")
        self.state = "open"
        self.y -= 6
    
    def reset(self):
        if self.state == "open":
            self.img = pygame.image.load("choppyorc/chest/chest_closed.png")
            self.y += 6
            self.state = "closed"
        

class Line:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.colour = (0, 255, 0)

class FLine(Line):
    def player_collision(self):
        if player.vy > 0:
            player.vy = 0
            player.y = self.start[1] - 61
            player.state = "on ground"

class CLine(Line):
    def player_collision(self):
        if player.vy < 0:
            player.vy = 0

class LLine(Line):
    def player_collision(self):
        if player.vx < 0:
            player.vx = 0
        
class LLine_NoStick(LLine):
    pass

class RLine(Line):
    def player_collision(self):
        if player.vx > 0:
            player.vx = 0

class RLine_NoStick(RLine):
    pass


def signum(x):
    if x != 0:
        return x / abs(x)
    return 0

if __name__ == "__main__":
    main()
