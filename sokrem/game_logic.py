import pygame
from . import level_gen
from .assets import get_asset
from .image_loader import get_sprite

# Win Logic
def check_for_win(
    level_id: int,
) -> bool | None:

    try:
        number_of_red_points = len(level_gen.LEVELS_REDS[level_id])
        successful_boxes = 0

        for i, row in enumerate(level_gen.LEVELS_COP[level_id]):
            for j, col in enumerate(row):
                if col == level_gen.SUCCESSFUL_BOX:
                    successful_boxes += 1

        if successful_boxes == number_of_red_points:
            return True
        return False
    except IndexError:
        print("You have reached the end of the game.")

# Displaying the buttons for mobile users
def display_buttons(surface, button_size):
    size = (button_size, button_size)
    # Up button
    up_image, up_rect = get_sprite('sprites/up_button.png', size, ((surface.get_width() // 2) + 100, (surface.get_height() // 2) + 400))

    # Down button
    down_image, down_rect = get_sprite('sprites/down_button.png', size, ((surface.get_width() // 2) + 100, (surface.get_height() // 2) + 600))
    
    # Left button
    left_image, left_rect = get_sprite('sprites/left_button.png', size, ((surface.get_width() // 2), (surface.get_height() // 2) + 500))

    # Right button
    right_image, right_rect = get_sprite('sprites/right_button.png', size, ((surface.get_width() // 2) + 200, (surface.get_height() // 2) + 500))

    # Undo button
    undo_image, undo_rect = get_sprite('sprites/undo_button.png', size, ((surface.get_width() // 2) - 200, (surface.get_height() // 2) + 400))
    
    # Back to main menu button
    back_image, back_rect = get_sprite('sprites/back_button.png', size, ((surface.get_width() // 2) - 200, (surface.get_height() // 2) + 600))
    
    images = [
    	up_image,
    	down_image,
    	left_image,
    	right_image,
    	undo_image,
    	back_image
    ]

    rects = [
        up_rect,
        down_rect,
        left_rect,
        right_rect,
        undo_rect,
        back_rect
    ]

    for i, rect in enumerate(rects):
        surface.blit(images[i], rect)

    return rects