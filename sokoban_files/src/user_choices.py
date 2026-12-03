import pygame
from src.image_loader import get_sprite

def user_choice_ui(surface, clock):
	running = True
	FPS = 60
	
	is_random = False
	
	# Normal mode button
	normal_image, normal_rect = get_sprite('sprites/mm_button.png', (300, 100), (surface.get_width() // 2, surface.get_height() // 2 - 100))
	
	# Random mode button
	random_image, random_rect = get_sprite('sprites/mm_button.png', (300, 100), (surface.get_width() // 2, surface.get_height() // 2 + 100))
	
	while running:
		for ev in pygame.event.get():
			if ev.type == pygame.QUIT:
				running = False
				
			elif ev.type == pygame.MOUSEBUTTONDOWN:
				if random_rect.collidepoint(ev.pos):
					is_random = True
					running = False
				elif normal_rect.collidepoint(ev.pos):
					running = False
		
		surface.fill((0, 0, 0))
		
		surface.blit(normal_image, normal_rect)
		surface.blit(random_image, random_rect)
		
		pygame.display.flip()
		clock.tick(FPS)
	
	return is_random