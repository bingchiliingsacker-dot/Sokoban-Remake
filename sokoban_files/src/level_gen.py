import pygame
import copy
from levels.level_structures import LEVELS_ORG
from .constants import *
from .assets import get_asset
from .image_loader import get_sprite
import random

LEVELS_REDS = []

for level in LEVELS_ORG:
    red_points = []

    for i, row in enumerate(level):
        for j, col in enumerate(row):
            if col == RED_POINT or col == SUCCESSFUL_BOX:
                red_points.append((i, j))

    LEVELS_REDS.append(red_points)

# This is where the loaders and updaters modify on
LEVELS_COP = copy.deepcopy(LEVELS_ORG)

TILE_SIZE = 50

MARGIN = 30

def load_level(level_id: int, screen):
    try:
        level = LEVELS_COP[level_id]
        
        rows = len(level)
        cols = len(level[0])
        
        screen_width = screen.get_width()
        screen_height = screen.get_height()
        
        available_width = screen_width - MARGIN * 2
        available_height = screen_height - MARGIN * 2
        
        scale_x = available_width / (cols * TILE_SIZE)
        scale_y = available_height / (rows * TILE_SIZE)
        
        scale = min(scale_x, scale_y)
        
        tile_size = int(TILE_SIZE * scale)
        
        level_width = cols * tile_size
        level_height = rows * tile_size

        offset_x = (screen_width - level_width) // 2
        offset_y = (screen_height - level_height) // 2
        
        tile_dim = (tile_size, tile_size)
        for r, tiles in enumerate(LEVELS_COP[level_id]):
            for c, tile in enumerate(tiles):
                x = c * tile_size + offset_x
                y = r * tile_size + offset_y

                if tile == WALL:
                    image, rect = get_sprite('sprites/wall.png', tile_dim, (x, y), True)

                elif tile == SPACE:
                    rect = pygame.Rect(x, y, tile_size, tile_size)
                    pygame.draw.rect(screen, (0, 0, 0), rect)
                    continue

                elif tile == PLAYER:
                    image, rect = get_sprite('player_sprites/miguel/player.png', tile_dim, (x, y), True)

                elif tile == BOX:
                    image, rect = get_sprite('sprites/box_normal.png', tile_dim, (x, y), True)
                    
                elif tile == SUCCESSFUL_BOX:
                	image, rect = get_sprite('sprites/box_successful.png', tile_dim, (x, y), True)

                elif tile == RED_POINT:
                    image, rect = get_sprite('sprites/red_point.png', (tile_size - 10, tile_size - 10), (x + tile_size // 2, y + tile_size // 2))
                
                screen.blit(image, rect)

    except IndexError:
        print("You have reached the end of the game.")