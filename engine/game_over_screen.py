import pygame


class GameOverScreen:

    def __init__(self):

        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.menu_font = pygame.font.SysFont("arial", 30)

        self.options = ["YES", "NO"]
        self.selected_index = 0

    def reset_selection(self):
        self.selected_index = 0

    def move_selection(self, direction):
        self.selected_index = (
            self.selected_index + direction
        ) % len(self.options)

    def get_option_rects(self, screen):
        center_x = screen.get_width() // 2
        center_y = screen.get_height() // 2

        return [
            pygame.Rect(center_x - 75, center_y + 30 + i * 50, 150, 40)
            for i in range(len(self.options))
        ]

    def handle_event(self, event, screen):

        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_UP, pygame.K_w):
                self.move_selection(-1)

            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.move_selection(1)

            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                return self.options[self.selected_index]

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            for index, rect in enumerate(self.get_option_rects(screen)):
                if rect.collidepoint(event.pos):
                    self.selected_index = index
                    return self.options[index]

        return None

    def draw(self, screen):

        width, height = screen.get_size()

        # Darken the gameplay scene
        overlay = pygame.Surface((width, height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 210))
        screen.blit(overlay, (0, 0))

        title = self.title_font.render(
            "GAME OVER", True, (255, 255, 255)
        )

        prompt = self.menu_font.render(
            "Continue?", True, (220, 220, 220)
        )

        screen.blit(
            title,
            title.get_rect(center=(width // 2, height // 2 - 100))
        )

        screen.blit(
            prompt,
            prompt.get_rect(center=(width // 2, height // 2 - 35))
        )

        for index, rect in enumerate(self.get_option_rects(screen)):

            selected = index == self.selected_index

            color = (255, 220, 80) if selected else (180, 180, 180)

            label = self.menu_font.render(
                self.options[index],
                True,
                color
            )

            screen.blit(label, label.get_rect(center=rect.center))