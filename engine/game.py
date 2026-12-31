import pygame

from engine.entities.player import Player
from engine.renderer import Renderer
from engine.input_handler import InputHandler
from engine.physics.collision import CollisionSystem
from engine.camera import Camera
from pathlib import Path
from engine.debug_overlay import DebugOverlay
from engine.levels.level_manager import LevelManager
from engine.interactions.interaction_handler import InteractionHandler
from engine.game_over_screen import GameOverScreen


class Game:

    def __init__(self):
        pygame.init()

        # Window configuration
        self.width = 800
        self.height = 600
        self.fps = 30

        # Initialize display
        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        # Initialize transition state
        self.transition_locked = False

        pygame.display.set_caption("Platformer")

        # Game clock
        self.clock = pygame.time.Clock()

        # Initialize renderer
        self.renderer = Renderer(self.screen)

        # Initialize debug overlay
        self.debug_overlay = DebugOverlay()

        # Initialize Game Over screen
        self.game_over_screen = GameOverScreen()

        # Initialize input handler
        self.input_handler = InputHandler()

        # Locate our level directory
        project_root = Path(__file__).resolve().parent.parent

        level_directory = project_root / "assets" / "levels"

        # Initialize level management
        self.level_manager = LevelManager(level_directory)

        # Register available levels
        self.level_manager.register_level("level_01.json")
        self.level_manager.register_level("level_02.json")

        # Load the first level
        self.level = self.level_manager.load_level(0)

        # Create the player at the level's spawn position
        self.player = Player(
            self.level.spawn_x,
            self.level.spawn_y,
            32,
            48,
            (0, 100, 255)
        )

        #Sets camera
        self.camera = Camera(
            self.width,
            self.height,
            self.level.width,
            self.level.height
        )

        # Combine the player with the level's entities
        self.entities = [self.player] + self.level.entities

        # Running state
        self.running = True

    def next_level(self):

        # Load the next level
        self.level = self.level_manager.next_level()

        # Reset player position
        self.player.x = float(self.level.spawn_x)
        self.player.y = float(self.level.spawn_y)

        # Reset movement and physics state
        self.player.velocity_x = 0
        self.player.velocity_y = 0
        self.player.grounded = False

        # Replace old level entities
        self.entities = [self.player] + self.level.entities

        # Update camera world dimensions
        self.camera.world_width = self.level.width
        self.camera.world_height = self.level.height

        # Immediately reposition camera
        self.camera.follow(self.player)

        print(
            f"Loaded level {self.level_manager.current_index + 1}"
        )

    def run(self):
        while self.running:
            # Limit delta time to prevent large physics jumps during frame drops
            dt = min(self.clock.tick(self.fps) / 1000.0, 0.05)

            self.handle_events()

            self.update(dt)

            self.render()

        pygame.quit()

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False
                continue

            # Handle Game Over menu
            if not self.player.alive:

                choice = self.game_over_screen.handle_event(
                    event,
                    self.screen
                )

                if choice == "YES":
                    self.restart_level()

                elif choice == "NO":
                    self.running = False

                continue

            # Toggle debug overlay
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                self.debug_overlay.toggle()

            # Switch to next level
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_n:
                self.next_level()

            # Handle jumping
            elif self.input_handler.get_jump_input(event):
                self.player.jump()

    def update(self, dt):

        # Stop gameplay updates if the player is dead
        if not self.player.alive:
            return

        # Get horizontal movement input
        direction = self.input_handler.get_horizontal_input()

        # Check sprint input
        keys = pygame.key.get_pressed()

        sprinting = (
                keys[pygame.K_LSHIFT]
                or keys[pygame.K_RSHIFT]
        )

        # Calculate desired movement speed
        movement_speed = self.player.speed

        if sprinting:
            movement_speed *= self.player.sprint_multiplier

        # Ground movement
        if self.player.grounded:

            # Normal movement and sprinting
            self.player.velocity_x = direction * movement_speed

        # Air movement
        else:

            # No directional input: preserve existing momentum
            if direction == 0:
                pass

            # Moving in the same direction
            elif self.player.velocity_x * direction > 0:

                # Preserve existing speed unless accelerating
                if abs(self.player.velocity_x) < movement_speed:
                    self.player.velocity_x = direction * movement_speed

            # Moving in the opposite direction or starting from rest
            else:

                # Allow directional correction
                self.player.velocity_x = direction * self.player.speed

        # Update physical movement
        solids = self.level.get_solids()

        CollisionSystem.move(self.player, solids, dt)

        #Enforce level horizontal boundaries
        CollisionSystem.constrain_to_world(
            self.player,
            self.level.width
        )

        #Implements instant death if player falls into pits
        fell_out_of_world = CollisionSystem.constrain_vertical(
            self.player,
            self.level.height
        )

        if fell_out_of_world:
            self.player.kill()

            print("Player fell out of the world!")

            return

        # Update damage cooldown
        self.player.update_damage_cooldown(dt)

        # Process gameplay interactions
        transition = InteractionHandler.handle(
            self.player,
            self.level.entities
        )

        if transition is None:

            # Player isn't touching a doorway.
            # Allow the next doorway to activate.
            self.transition_locked = False

        elif not self.transition_locked:

            # Player touched a doorway and transitions are allowed.
            self.transition_locked = True

            # Load the destination level.
            self.transition_to_level(transition)

        # Synchronize active entities
        self.entities = [self.player] + self.level.entities

        # Update camera
        self.camera.follow(self.player)

    def render(self):

        self.screen.fill((30, 30, 30))

        for entity in self.entities:
            self.renderer.draw_entity(entity, self.camera)

        # Draw debug information over the game
        self.debug_overlay.draw(
            self.screen,
            self.player,
            self.level_manager,
            self.clock,
            self.entities
        )

        # Draw Game Over screen if player is dead
        if not self.player.alive:
            self.game_over_screen.draw(self.screen)

        # Update display
        pygame.display.flip()

    def transition_to_level(self, transition):

        # Load destination level
        self.level = self.level_manager.load_level(
            transition.destination_level
        )

        # Move player to destination
        self.player.x = float(transition.spawn_x)
        self.player.y = float(transition.spawn_y)

        # Reset movement
        self.player.velocity_x = 0
        self.player.velocity_y = 0
        self.player.grounded = False

        # Update active entities
        self.entities = [self.player] + self.level.entities

        # Update camera dimensions
        self.camera.world_width = self.level.width
        self.camera.world_height = self.level.height

        self.camera.follow(self.player)

        print(
            f"Transitioned to level "
            f"{transition.destination_level + 1}"
        )

    def restart_level(self):

        # Reload the current level from its original JSON configuration
        current_level = self.level_manager.current_index

        self.level = self.level_manager.load_level(current_level)

        # Restore player position
        self.player.x = float(self.level.spawn_x)
        self.player.y = float(self.level.spawn_y)

        # Reset movement
        self.player.velocity_x = 0
        self.player.velocity_y = 0
        self.player.grounded = False

        # Restore health and life
        self.player.health = self.player.max_health
        self.player.alive = True
        self.player.damage_timer = 0

        # Reset transition state
        self.transition_locked = False

        # Reset menu selection
        self.game_over_screen.reset_selection()

        # Rebuild active entity list
        self.entities = [self.player] + self.level.entities

        # Update camera dimensions
        self.camera.world_width = self.level.width
        self.camera.world_height = self.level.height

        self.camera.follow(self.player)

        print(f"Restarted level {current_level + 1}")