import pygame
from .assets import get_asset
from functools import lru_cache

# Helper function for image loading/transforming
@lru_cache(maxsize=None)
def load_image(path, size):
	image = pygame.image.load(
		get_asset(
			path
		)
	).convert_alpha()
	
	return pygame.transform.scale(
		image,
		size
	)
	
def get_sprite(path, size, center, topleft=False):
	image = load_image(path, size)
	
	return image, image.get_rect(center=center) if not topleft else image.get_rect(topleft=center)