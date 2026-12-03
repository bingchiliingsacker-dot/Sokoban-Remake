import pygame
from src.level_modes import classic
from src.image_loader import get_sprite

pygame.init()

WIDTH, HEIGHT = 800, 600

surface = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

FPS = 60

icon = pygame.image.load(get_asset('icon/sokoban.jpg')).convert_alpha()

pygame.display.set_icon(icon)

pygame.display.set_caption('Sokoban-Remake')

def create_menu_layout(surface):
    width, height = surface.get_size()

    center_x = width // 2

    # Scale UI based on the screen size.
    scale = min(width / 800, height / 600)

    button_width = int(300 * scale)
    button_height = int(100 * scale)

    title_width = int(500 * scale)
    title_height = int(300 * scale)

    # Classic button
    classic_image, classic_button = get_sprite(
        'sprites/mm_button.png',
        (button_width, button_height),
        (center_x, int(height * 0.65))
    )

    font_size = max(24, int(48 * scale))
    classic_font = pygame.font.Font(None, font_size)

    classic_text = classic_font.render(
        'Classic',
        True,
        (255, 255, 255)
    )

    classic_rect = classic_text.get_rect(
        center=classic_button.center
    )

    # Title
    title_image, title_screen = get_sprite(
        'sprites/title_image.png',
        (title_width, title_height),
        (center_x, int(height * 0.27))
    )

    return (
        title_image,
        title_screen,
        classic_image,
        classic_button,
        classic_text,
        classic_rect
    )


(
    title_image,
    title_screen,
    classic_image,
    classic_button,
    classic_text,
    classic_rect
) = create_menu_layout(surface)


running = True

while running:
    for ev in pygame.event.get():

        if ev.type == pygame.QUIT:
            running = False

        elif ev.type == pygame.VIDEORESIZE:
            surface = pygame.display.set_mode(
                ev.size,
                pygame.RESIZABLE
            )

            (
                title_image,
                title_screen,
                classic_image,
                classic_button,
                classic_text,
                classic_rect
            ) = create_menu_layout(surface)

        elif ev.type == pygame.MOUSEBUTTONDOWN:

            if classic_button.collidepoint(ev.pos):
                classic.main(surface, clock)

    surface.fill((0, 0, 0))

    surface.blit(title_image, title_screen)
    surface.blit(classic_image, classic_button)
    surface.blit(classic_text, classic_rect)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
