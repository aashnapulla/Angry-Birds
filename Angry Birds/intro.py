import pygame
from settings import *

def draw_text_with_outline(surface, text, font, x, y, text_color, outline_color):
    text_surface = font.render(text, True, outline_color)
    offsets = [(-1,-1), (-1,1), (1,-1), (1,1)]
    for ox, oy in offsets:
        surface.blit(text_surface, (x + ox, y + oy))
    text_surface = font.render(text, True, text_color)
    surface.blit(text_surface, (x, y))

def show_intro_screen(screen, width, height):
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            if start.is_Clicked(): 
                running = False
        screen.blit(Background, (0, 0))
        screen.blit(Logo, (300,125))
        screen.blit(start.img, start.rect)
        
        pygame.display.flip()
    
    return True

def get_player_names(screen, width, height):
    player1_name = ""
    player2_name = ""
    active_input = 1  
    
    input_rect1 = pygame.Rect(width//2 + 10 , height//2 - 100, 250, 40)
    input_rect2 = pygame.Rect(width//2 + 10, height//2 , 250, 40)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return None
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_rect1.collidepoint(event.pos):
                    active_input = 1
                elif input_rect2.collidepoint(event.pos):
                    active_input = 2
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    if active_input == 1:
                        player1_name = player1_name[:-1]
                    else:
                        player2_name = player2_name[:-1]
                else:
                    if active_input == 1 and len(player1_name) < 12:
                        player1_name += event.unicode
                    elif active_input == 2 and len(player2_name) < 12:
                        player2_name += event.unicode
        
        screen.blit(Background,(0,0))

        # title
        title = font.render("Enter Player Names", True, (0, 0, 0))
        screen.blit(title, (width//2 - title.get_width()//2 + 25, height//4 - 50))
        
        # input boxes
        pygame.draw.rect(screen, (0, 0, 0) if active_input == 1 else (200, 200, 200), input_rect1, 2)
        pygame.draw.rect(screen, (0, 0, 0) if active_input == 2 else (200, 200, 200), input_rect2, 2)
        
        # labels
        label1 = input_font.render("Player 1:", True, (0, 0, 0))
        label2 = input_font.render("Player 2:", True, (0, 0, 0))
        screen.blit(label1, (input_rect1.x - 220, input_rect1.y ))
        screen.blit(label2, (input_rect2.x - 220, input_rect2.y ))
        
        # Text
        text_surface1 = input_font.render(player1_name, True, (0, 0, 0))
        text_surface2 = input_font.render(player2_name, True, (0, 0, 0))
        screen.blit(text_surface1, (input_rect1.x + 5, input_rect1.y -5))
        screen.blit(text_surface2, (input_rect2.x + 5, input_rect2.y - 5))
        
        
        
        pygame.display.flip()
    
    return player1_name or "Player 1", player2_name or "Player 2"


def level_screen():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False
            if lvl1.is_Clicked(): 
                Game.GameState.level = "1"
                running = False
            if lvl2.is_Clicked(): 
                Game.GameState.level = "2"
                running = False 
        screen.blit(Background,(0,0))
        screen.blit(lvl1.img, lvl1.rect)
        screen.blit(lvl2.img, lvl2.rect)
        title = font.render("level", True, (0, 0, 0))
        screen.blit(title, (430, 150))
        pygame.display.flip()

def check_game_over(Player1, Player2):
    player1_fort_destroyed = all(not block.alive for block in Player1_fort)
    player2_fort_destroyed = all(not block.alive for block in Player2_fort)
    
    if player1_fort_destroyed:
        Game.GameState.winner = Player2
        Game.GameState.current_state = "gameover"
    elif player2_fort_destroyed:
        Game.GameState.winner = Player1
        Game.GameState.current_state = "gameover"

def show_game_over_screen(screen, winner):
    screen.blit(Background, (0,0)) 

    title_font = pygame.font.Font("media/fonts/angrybirds-regular.ttf", 72)
    text_font = pygame.font.Font("media/fonts/angrybirds-regular.ttf", 36)

    title = title_font.render("GAME OVER", True, (0, 0, 0))
    winner_text = text_font.render(f"{Game.GameState.winner.name} Wins!", True, (0, 0, 0))
    restart = text_font.render("Press R to Restart or Q to Quit", True, (0, 0, 0))

    screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, SCREEN_HEIGHT//2 - 100))
    screen.blit(winner_text, (SCREEN_WIDTH//2 - winner_text.get_width()//2, SCREEN_HEIGHT//2))
    screen.blit(restart, (SCREEN_WIDTH//2 - restart.get_width()//2, SCREEN_HEIGHT//2 + 50))
    
    pygame.display.flip()
    
    # Wait for player input
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return "restart"
                elif event.key == pygame.K_q:
                    pygame.quit()
                    exit()