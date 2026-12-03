import pygame
from src.assets import get_asset
from src import level_gen, level_upd
from enum import Enum
from src.game_logic import *
import random
import math



def main(surface, clock, is_random=False):
	# Initialize the rects so that no gamebreakers can crash my game
	up, down, left, right, undo, back = display_buttons(surface, 100)
	
	FPS = 60
	
	running = True
	level = 0
	
	LEVELS_IDS = [i for i in range(10)]
	
	# Experimental feature, has a ton of bugs if set to true
	if is_random:
		seed = random.randint(0, math.factorial(10))
		
		random.seed(seed)
		random.shuffle(level_gen.LEVELS_COP)
		
		random.seed(seed)
		random.shuffle(level_gen.LEVELS_REDS)
		
		random.seed(seed)
		random.shuffle(LEVELS_IDS)
	
	# Main loop
	while running:
	    for ev in pygame.event.get():
	        if ev.type == pygame.QUIT or level >= len(level_gen.LEVELS_COP):
	            running = False
	            
	        elif ev.type == pygame.VIDEORESIZE:
	        	surface = pygame.display.set_mode(
	        		ev.size
	        	)
	        	up, down, left, right, undo, back = display_buttons(surface, 100)
	
	        elif ev.type == pygame.MOUSEBUTTONDOWN:
	            if up.collidepoint(ev.pos):
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.UP
	                )
	            elif down.collidepoint(ev.pos):
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.DOWN
	                )
	            elif left.collidepoint(ev.pos):
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.LEFT
	                )
	            elif right.collidepoint(ev.pos):
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.RIGHT
	                )
	            elif undo.collidepoint(ev.pos):
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.UNDO
	                )
	                
	            elif back.collidepoint(ev.pos):
	            	level = 0
	            	level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.UNDO
	                )
	            	running = False
	
	        elif ev.type == pygame.KEYDOWN:
	            keys = pygame.key.get_pressed()
	
	            if keys[pygame.K_UP] or keys[pygame.K_w]:
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.UP
	                )
	
	            elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.DOWN
	                )
	
	            elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.LEFT
	                )
	
	            elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.RIGHT
	                )
	
	            elif keys[pygame.K_e]:
	                level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.UNDO
	                )
	                
	            elif keys[pygame.K_q]:
	            	level = 0
	            	level_upd.player_action(
	                    LEVELS_IDS[level],
	                    level_upd.Direction.UNDO
	                )
	            	running = False
	
	    surface.fill((0, 0, 0))
	
	    level_gen.load_level(LEVELS_IDS[level], surface)
	
	    up, down, left, right, undo, back = display_buttons(surface, 100)
	
	    pygame.display.flip()
	    clock.tick(FPS)
	
	    if check_for_win(level):
	        level += 1
	        print(level)
	return
