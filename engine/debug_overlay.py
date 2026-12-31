import pygame


class DebugOverlay:

    def __init__(self):

        self.visible = False

        self.font = pygame.font.SysFont(
            "consolas",
            18
        )

        self.text_color = (255, 255, 255)
        self.background_color = (15, 15, 15, 210)

        self.padding = 10
        self.line_height = 24

    def toggle(self):

        self.visible = not self.visible

    def draw(self, screen, player, level_manager, clock, entities):

        if not self.visible:
            return

        # Gather current gameplay information
        lines = [
            "DEBUG MODE [P]",
            f"Level: {level_manager.current_index + 1}",
            f"Player X: {player.x:.2f}",
            f"Player Y: {player.y:.2f}",
            f"Velocity X: {player.velocity_x:.2f}",
            f"Velocity Y: {player.velocity_y:.2f}",
            f"Sprinting: {abs(player.velocity_x) > player.speed}",
            f"Grounded: {player.grounded}",
            f"Health: {player.health}/{player.max_health}",
            f"Alive: {player.alive}",
            f"FPS: {clock.get_fps():.1f}",
            f"Entities: {len(entities)}"
        ]

        # Determine panel dimensions
        panel_width = 270

        panel_height = (
            len(lines) * self.line_height
            + self.padding * 2
        )

        # Create transparent background
        panel = pygame.Surface(
            (panel_width, panel_height),
            pygame.SRCALPHA
        )

        panel.fill(self.background_color)

        # Draw each line
        for index, line in enumerate(lines):

            text_surface = self.font.render(
                line,
                True,
                self.text_color
            )

            panel.blit(
                text_surface,
                (
                    self.padding,
                    self.padding + index * self.line_height
                )
            )

        # Draw panel in upper-left corner
        screen.blit(panel, (10, 10))