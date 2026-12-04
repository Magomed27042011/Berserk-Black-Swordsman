import pygame 

pygame.init()
clock = pygame.time.Clock()
pygame.mixer.init()

screen = pygame.display.set_mode((1100, 705))
pygame.display.set_caption("Berserk — The Black Swordsman")

bg_anim = [
    pygame.image.load('Berserk icons/bg_img.png').convert_alpha(),
    pygame.transform.scale(pygame.image.load('Berserk icons/bg_img2.png').convert_alpha(),(1100,705)),
    pygame.transform.scale(pygame.image.load('Berserk icons/bg_img3.png').convert_alpha(),(1100,705)),
    pygame.transform.scale(pygame.image.load('Berserk icons/bg_img4.png').convert_alpha(),(1100,705)),
    pygame.transform.scale(pygame.image.load('Berserk icons/bg_img5.png').convert_alpha(),(1100,705))
]
bg = pygame.image.load('Berserk icons/bg_img.png').convert_alpha()
bg_animation_delay = 900
bg_anim_count = 0
start_bg = pygame.image.load('Berserk icons/start_bg.png').convert_alpha()
lose_bg = pygame.image.load('Berserk icons/start_bg.png').convert_alpha()
pygame.display.set_icon(pygame.image.load("Berserk icons/icon.jpg"))

gats_anim = [
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img1.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img2.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img3.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img4.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img5.png').convert_alpha(),(179, 164))
]
guts_anim_right = [
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img6.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/berserk_img8.png').convert_alpha(),(179, 164))
]
apostol_anim = [
    pygame.transform.scale(pygame.image.load('Berserk icons/appostol1.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/appostol2.png').convert_alpha(),(179, 164)),
    pygame.transform.scale(pygame.image.load('Berserk icons/appostol3.png').convert_alpha(),(179, 164))
]
jump_img = pygame.transform.scale(pygame.image.load('Berserk icons/guts_jump.png').convert_alpha(),(179, 164))

appostol_anim_count = 0
appostol_x = 1000
appostol_y = 450
appostol_timer = pygame.USEREVENT + 1
appostol_speed = 2
pygame.time.set_timer(appostol_timer, 2200)
all_appostols_in_game = []

player_anim_count = 1
player_anim_count2 = 0
player_speed = 1
guts_x = 230
guts_y = 435
is_jump = False
jump_count = 12
jump_velocity = 0
gravity = 0.45 
jump_strengh = -13

is_atak = False
atak_img = pygame.transform.scale(pygame.image.load('Berserk icons/guts_atak.png').convert_alpha(),(179, 164))
atak_duration = 250
atak_start = 0

guts_hard = 3
heart_img = pygame.image.load('icons/heart1.png').convert_alpha()
heart = pygame.transform.scale(heart_img, (45, 45))
last_hit_time = 0
hit_cooldown = 1000

bullet = pygame.transform.scale(pygame.image.load('Berserk icons/strela.png').convert_alpha(),(80 , 34))
bullet_left = 10
bullets = []
guts_arbalet_atak = pygame.transform.scale(pygame.image.load('Berserk icons/Guts_arbalet_atak.png').convert_alpha(),(260, 164))
bullets_count = 10

fire_boll = pygame.transform.scale(pygame.image.load('Berserk icons/fire_ball.png').convert_alpha(),(70, 32))
fire_boll_left = 25
fire_bolls = []
guts_fire_boll_atak = pygame.transform.scale(pygame.image.load('Berserk icons/Guts_pushka_atak.png').convert_alpha(),(260, 164))
fire_boll_count = 1

animation_dielay = 180
bg_last_update = pygame.time.get_ticks()
last_update = pygame.time.get_ticks()
last_update2 = pygame.time.get_ticks()
appostol_last_update = pygame.time.get_ticks()

overlay = pygame.Surface((1100,705))
overlay.set_alpha(65)
overlay.fill((18, 12, 30))

orig_rect = guts_anim_right[0].get_rect(topleft=(guts_x, guts_y))
player_rect = orig_rect.inflate(-50,-40)

label = pygame.font.Font('fonts/Cinzel-Bold.ttf', 48)
start_label = label.render("PLAY" ,False, (150, 35, 45))
start_label_rect = start_label.get_rect(center=(550,330))
close_label = label.render("CLOSE" ,False, (150, 35, 45))
close_label_rect = start_label.get_rect(center=(527,390))
restart_label = label.render("RESTART" ,False, (150, 35, 45))
restart_label_rect = restart_label.get_rect(center=(505,330))

Guts = 'sounds/Berserk1.mp3'
pygame.mixer.music.load(Guts)
pygame.mixer.music.play(-1)
Murder = 'sounds/Berserk3.mp3'

gameplay = "start_mode"
runing = True

while runing:
    keys = pygame.key.get_pressed()
    current_time = pygame.time.get_ticks()
    
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
           if gameplay == 'game' and not is_atak:
              is_atak = True
              atak_start = current_time
        if event.type == pygame.KEYUP and event.key == pygame.K_q and bullet_left!=0:
            bullets.append(bullet.get_rect(topleft=(guts_x+145,guts_y+25)))
            bullet_left-=1
        if event.type == pygame.KEYUP and event.key == pygame.K_e and fire_boll_left!=0 and fire_boll_count<=1:
            fire_bolls.append(fire_boll.get_rect(topleft=(guts_x+145,guts_y+25)))
            fire_boll_left-=1
            fire_boll_count-=1
        if event.type == pygame.QUIT:
            runing = False 
        if event.type == appostol_timer and gameplay == 'game':
           all_appostols_in_game.append({
                    "rect": apostol_anim[0].get_rect(topleft=(926, appostol_y)),
                    'anim_count': 0.0
           })
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if gameplay == "start_mode" and start_label_rect.collidepoint(event.pos):
                gameplay = "game"
                guts_x = 230
                guts_y = 435
                is_jump = False
                jump_velocity = 0
                pygame.mixer.music.stop()
                pygame.mixer.music.load(Murder)
                pygame.mixer.music.set_volume(0.35)
                pygame.mixer.music.play(-1)
            elif gameplay == "game over" and restart_label_rect.collidepoint(event.pos):
                gameplay = "game"
                pygame.mixer.music.stop()
                pygame.mixer.music.load(Murder)
                pygame.mixer.music.set_volume(0.35)
                pygame.mixer.music.play(-1)
                fire_boll_count=1
                guts_hard = 3
                guts_x = 230
                guts_y = 435
                all_appostols_in_game.clear()
                player_rect.topleft = (guts_x, guts_y)
                is_jump = False
                jump_velocity = 0
            elif close_label_rect.collidepoint(event.pos):
                runing = False

    if gameplay == "start_mode":
        screen.blit(start_bg,(0,0))
        screen.blit(overlay,(0,0))
        screen.blit(start_label,start_label_rect)
        screen.blit(close_label,close_label_rect)
        
    elif gameplay == "game":
        player_rect.topleft = (guts_x, guts_y)

        if current_time - bg_last_update >= bg_animation_delay:
            bg_anim_count += 1
            if bg_anim_count >= len(bg_anim):
                bg_anim_count = 0
            bg_last_update = current_time

        current_sprite = bg_anim[bg_anim_count]
        screen.blit(current_sprite, (0, 0))

        if current_time - last_update >= animation_dielay:
            player_anim_count += 1
            if player_anim_count >= len(gats_anim):
                player_anim_count = 0
            last_update = current_time

        if current_time - appostol_last_update >= animation_dielay:
            appostol_anim_count += 1
            if appostol_anim_count >= len(apostol_anim):
               appostol_anim_count = 0
            appostol_last_update = current_time

        if keys[pygame.K_RIGHT] or keys[pygame.K_d] or keys[pygame.K_LEFT] or keys[pygame.K_a]:
            current_sprite = guts_anim_right[player_anim_count2]
        else:
            current_sprite = gats_anim[player_anim_count]

        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and guts_x < 750:
            guts_x += player_speed
            if current_time - last_update2 >= animation_dielay:
                player_anim_count2 += 1
                if player_anim_count2 >= len(guts_anim_right):
                    player_anim_count2 = 0
                last_update2 = current_time
                
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and guts_x > 0:
            guts_x -= player_speed
            if current_time - last_update2 >= animation_dielay:
                player_anim_count2 += 1
                if player_anim_count2 >= len(guts_anim_right):
                    player_anim_count2 = 0
                last_update2 = current_time

        for i in range(guts_hard):
            screen.blit(heart, (20 + i * 50, 20))

        if bullets:
            for (i,el) in enumerate(bullets):
                screen.blit(bullet,(el.x, el.y))
                el.x += 9
                if el.left >= 1100:
                    bullets.remove(el)
                    continue
                if all_appostols_in_game:
                    for(index, appostol_el) in enumerate(all_appostols_in_game):
                        if el.colliderect(appostol_el["rect"]):
                            all_appostols_in_game.pop(index)
                            bullets.pop(i)

        if fire_bolls and fire_boll_count==0:
            for (i,el) in enumerate(fire_bolls):
                screen.blit(fire_boll,(el.x, el.y))
                el.x += 9
                if el.left >= 1100:
                    fire_bolls.remove(el)
                    continue
                if all_appostols_in_game:
                    for(index, appostol_el) in enumerate(all_appostols_in_game):
                        if el.colliderect(appostol_el["rect"]):
                            all_appostols_in_game.pop(index)
                            fire_bolls.pop(i)

        if not is_jump:
            if keys[pygame.K_SPACE]:
                is_jump = True
                jump_velocity = jump_strengh
        else:
            guts_y += jump_velocity
            jump_velocity += gravity
            if guts_y >= 435:
                guts_y = 435
                is_jump = False
                jump_velocity = 0

        if is_jump == False and is_atak:
            if current_time - atak_start >= atak_duration:
               is_atak = False

        attack_rect = pygame.Rect(guts_x + 70, guts_y + 20, 110, 120) if is_atak else None

        surviving_apostols = []
        for apostol in all_appostols_in_game:
            apostol["rect"].x -= appostol_speed
            
            appostol_hitbox = apostol["rect"].inflate(-40, -30)
            appostol_hitbox.center = apostol["rect"].center

            hit_by_sword = False
            if is_atak and attack_rect and attack_rect.colliderect(appostol_hitbox):
                hit_by_sword = True  
            hit_player = False
            if player_rect.colliderect(appostol_hitbox) and not hit_by_sword:
                if current_time - last_hit_time >= hit_cooldown:
                 guts_hard-=1
                 hit_player = True
                 if guts_hard<=0:
                  pygame.mixer.music.stop()
                  gameplay = 'game over'
                 continue

            if not hit_by_sword and not hit_player and apostol["rect"].x > -179:
                surviving_apostols.append(apostol)

        all_appostols_in_game = surviving_apostols

        for apostol in all_appostols_in_game:
            screen.blit(apostol_anim[appostol_anim_count], apostol["rect"].topleft)

        if is_jump:
            screen.blit(jump_img, (guts_x, guts_y))
        elif is_atak:
            screen.blit(atak_img, (guts_x, guts_y))
        elif bullets:
            screen.blit(guts_arbalet_atak,(guts_x, guts_y))
        elif fire_bolls:
            screen.blit(guts_fire_boll_atak,(guts_x, guts_y))
        else:
            screen.blit(current_sprite, (guts_x, guts_y))
            
        player_rect.topleft = (guts_x, guts_y)

    elif gameplay == "game over":
        screen.blit(lose_bg, (0,0))
        screen.blit(overlay, (0,0))
        screen.blit(restart_label, restart_label_rect)
        screen.blit(close_label, close_label_rect)

    pygame.display.update()
    clock.tick(90)

pygame.quit()