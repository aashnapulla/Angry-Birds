from settings import *
import time
import intro as intro
import random


wind_direction = pygame.USEREVENT + 1
pygame.time.set_timer(wind_direction, 5000)
game_start_time = time.time()
GAME_DURATION = 2 * 60  


Active_bird = None
font = pygame.font.Font(f"media/fonts/angrybirds-regular.ttf", 36)


# Main game loop
while True:
    if Game.GameState.current_state == "intro":
        # Intro
        intro.show_intro_screen(screen, SCREEN_WIDTH, SCREEN_HEIGHT)

        # Get player names
        player1_name, player2_name = intro.get_player_names(screen, SCREEN_WIDTH, SCREEN_HEIGHT)


        Player1 = Game.Player(1, initial_pos, player1_name)
        Player2 = Game.Player(2, initial_pos2, player2_name)
        Active_player = Player1
  
        Player1.original_birds = [
            Game.Red([325, 500], resize_bird("media/images/birds/redbird.png").convert_alpha()),
            Game.Black([300,500], resize_bird("media/images/birds/black.png").convert_alpha()),
            Game.Blue([275,500], resize_bird("media/images/birds/blue.png").convert_alpha()),
            Game.Yellow([250,500], resize_bird("media/images/birds/yellow.png").convert_alpha())
        ]

        
        Player2.original_birds = [
            Game.Red([675,500], resize_bird("media/images/birds/red2.png").convert_alpha()),
            Game.Black([700,500], pygame.transform.flip(resize_bird("media/images/birds/black.png"), 1, 0).convert_alpha()),
            Game.Blue([725,500], pygame.transform.flip(resize_bird("media/images/birds/blue.png"), 1, 0).convert_alpha()),
            Game.Yellow([750,500], pygame.transform.flip(resize_bird("media/images/birds/yellow.png"), 1, 0).convert_alpha())
        ]

        # Starting birds
        Player1.birds = [type(b)(b.spawnpos.copy(), b.img) for b in Player1.original_birds]
        Player2.birds = [type(b)(b.spawnpos.copy(), b.img) for b in Player2.original_birds]

        # Level
        intro.level_screen()
        if Game.GameState.level == "1":
            wind = 0
        elif Game.GameState.level == "2":
            wind= random.choice([-0.25,0.25])
        Game.GameState.current_state = "running"

    if Game. GameState.current_state == "running":
        PygameEvents = pygame.event.get()
        MousePosition = pygame.mouse.get_pos()

        for event in PygameEvents:
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                #Select Bird
                if Active_bird is None:  
                    for bird in Active_player.birds:  
                        if bird.rect.collidepoint(MousePosition):
                            Active_bird = bird
                            Active_bird.move_to_sling = True
                            sling_target = list(Active_player.pos)
                            Active_bird.drag = False
                            Active_bird.launched = False
                        
                            break

                elif Active_bird and Active_bird.rect.collidepoint(MousePosition) and not Active_bird.launched and not Active_bird.move_to_sling:
                    Active_bird.drag = True
                
                # Effects
                elif Active_bird.launched:
                    if isinstance(Active_bird, Game.Blue):
                        new_blues = Active_bird.effects()
                        if new_blues:
                            Active_player.birds.extend(new_blues)

                    elif isinstance(Active_bird, Game.Black):
                        target_fort = Player2_fort if Active_player == Player1 else Player1_fort
                        sound = Active_bird.effects(target_fort)
                        pygame.mixer.Channel(0).play(pygame.mixer.Sound(sound), maxtime=2000)
                        pygame.mixer.Channel(0).set_volume(0.5)
                        
                    
                    else:
                        Active_bird.effects()
            # Sling
            elif event.type == pygame.MOUSEMOTION:
                if Active_bird and Active_bird.drag and not Active_bird.launched:
                    Active_bird.pos = list(MousePosition)
                    Active_bird.rect.center = Active_bird.pos
            # Launch
            elif event.type == pygame.MOUSEBUTTONUP:
                if Active_bird and Active_bird.drag:
                    Active_bird.drag = False
                    Active_bird.launched = True
                    dx = Active_player.pos[0] - Active_bird.pos[0]
                    dy = Active_player.pos[1] - Active_bird.pos[1]
                    Active_bird.velocity = [dx * 0.2, dy * 0.2]
                    
            elif event.type == wind_direction:
                if Game.GameState.level == "1":
                    wind = 0
                elif Game.GameState.level == "2":
                    wind= random.choice([-0.25,0.25])

        # Menu Screen      
        if menu.is_Clicked():
            paused = True
            while paused:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        exit()

                    if sound.is_Clicked():
                        if sound.status == "off":
                            pygame.mixer.music.pause()
                            pygame.mixer.Channel(0).pause()
                        elif sound.status == "on":
                            pygame.mixer.music.unpause()
                            pygame.mixer.Channel(0).unpause()

                    if restart.is_Clicked():
                        Game.GameState.current_state = "restart"
                        paused = False
                    
                    if play.is_Clicked():
                        paused = False

            
                screen.blit(restart.img, restart.rect)
                screen.blit(sound.current_img, sound.rect)
                screen.blit(play.img, play.rect)
                pygame.display.update()
        
        # Collision detection
        if Active_bird and Active_bird.launched:
            target_fort = Player2_fort if Active_player == Player1 else Player1_fort
            for bird in Active_player.birds:
                if bird.launched:
                    handle_collisions(bird, target_fort, Active_player)


        # Background
        screen.blit(Background, (0, 0))
        screen.blit(menu.img, menu.rect)    
        screen.blit(catapult1, (350, 400))
        screen.blit(catapult2, (610, 400))

        #wind 
        if wind:
            if wind > 0:
                screen.blit(wind_img, (450,100))
            else:
                img = pygame.transform.flip(wind_img,1,0)
                screen.blit(img, (450,100))
        
        
        # Player info
        player1_text = font.render(f"{Player1.name}", True, (0, 0, 0))
        player2_text = font.render(f"{Player2.name}", True, (0, 0, 0))
        player1_score = font.render(f"{Player1.score}", True, (0, 0, 0))
        player2_score = font.render(f"{Player2.score}", True, (0, 0, 0))
        screen.blit(player1_text, (50, 100))
        screen.blit(player2_text, (SCREEN_WIDTH - 200, 100))
        screen.blit(player1_score, (75, 150))
        screen.blit(player2_score, (SCREEN_WIDTH - 150, 150))

        # Turn info
        turn_text = font.render(f"{Active_player.name}'s Turn", True, (0, 0, 0))
        screen.blit(turn_text, (SCREEN_WIDTH//2 - turn_text.get_width()//2, 50))
        
        # Timer
        remaining_time = max(0, int(GAME_DURATION - (time.time() - game_start_time)))
        minutes = remaining_time // 60
        seconds = remaining_time % 60
        timer_text = font.render(f"Time Left: {minutes:02}:{seconds:02}", True, (0, 0, 0))
        screen.blit(timer_text, (390, 10))

        # Birds and Forts
        for bird in Player1.birds + Player2.birds :
            if bird != Active_bird:
                screen.blit(bird.img, bird.rect)
        
        for w in Player1_fort + Player2_fort :
            if w.alive:
                screen.blit(w.img, w.rect)
    
        if Active_bird:
            screen.blit(Active_bird.img, Active_bird.rect)
            sling(Active_bird, Active_player)
            projectile(screen, Active_bird, Active_player)
            Active_bird.launch(wind)
            for bird in Active_player.birds:
                if bird.launched and bird != Active_bird:
                    bird.launch(wind)
                    screen.blit(bird.img, bird.rect)



        # Bird movement to sling
            if Active_bird.move_to_sling:
                lerp_speed = 0.4
                Active_bird.pos[0] += (sling_target[0] - Active_bird.pos[0]) * lerp_speed
                Active_bird.pos[1] += (sling_target[1] - Active_bird.pos[1]) * lerp_speed
                Active_bird.rect.center = Active_bird.pos

                if (abs(Active_bird.pos[0] - sling_target[0]) < 5 and 
                    abs(Active_bird.pos[1] - sling_target[1]) < 5):
                    Active_bird.pos = list(sling_target)
                    Active_bird.rect.center = Active_bird.pos
                    Active_bird.move_to_sling = False

        # Bird cleanup and turn switching
        if Active_bird and (Active_bird.pos[0] > 1000 or Active_bird.pos[0] < 0 or Active_bird.stopped()):
            if Active_bird in Active_player.birds:
                launched_birds =[]
                for bird in Active_player.birds: 
                    if bird.launched :    
                        launched_birds.append(bird)
                    
                for bird in launched_birds:
                    Active_player.birds.remove(bird)

            if len(Active_player.birds) == 0:
                Active_player.birds = [type(b)(b.spawnpos.copy(), b.img) for b in Active_player.original_birds]
            
            Active_player = Player2 if Active_player == Player1 else Player1
            Active_bird = None
        
        
        pygame.display.flip()
        clock.tick(60)
        # Game Over Conditions
        intro.check_game_over(Player1, Player2)
        if time.time() - game_start_time >= GAME_DURATION:
            if Player1.score > Player2.score:
                Game.GameState.winner = Player1.name
            elif Player2.score > Player1.score:
                Game.GameState.winner = Player2.name
            else:
                Game.GameState.winner = "Draw"
            
            Game.GameState.current_state = "gameover"

    # Gameover screen
    elif Game.GameState.current_state == "gameover":
        result = intro.show_game_over_screen(screen, Game.GameState.winner)
        Game.GameState.current_state = result
    
    #Restart
    elif Game.GameState.current_state == "restart":
            Game.GameState.current_state = "running"
            Game.GameState.winner = None

            for block in Player1_fort + Player2_fort:
                block.alive = True
                block.health = 100
                block.update()
            
            Player1.birds = [type(b)(b.spawnpos.copy(), b.img) for b in Player1.original_birds]
            Player2.birds = [type(b)(b.spawnpos.copy(), b.img) for b in Player2.original_birds]
            
            game_start_time = time.time()
            Active_player = Player1
            Active_bird = None