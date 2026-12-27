from engine.interactions.interaction_detector import InteractionDetector
from engine.entities.collectible import Collectible
from engine.entities.hazard import Hazard
from engine.entities.level_transition import LevelTransition


class InteractionHandler:

    @staticmethod
    def handle(player, entities):

        overlapping = InteractionDetector.get_overlapping_entities(
            player,
            entities
        )

        # Default: no level transition requested
        transition_request = None

        for entity in overlapping:

            if isinstance(entity, Collectible):

                InteractionHandler.handle_collectible(
                    player,
                    entity
                )

            elif isinstance(entity, Hazard):

                InteractionHandler.handle_hazard(
                    player,
                    entity
                )

            elif isinstance(entity, LevelTransition):

                transition_request = entity

        # Remove collected objects from the supplied list
        entities[:] = [
            entity for entity in entities
            if not (
                isinstance(entity, Collectible)
                and entity.collected
            )
        ]

        # Return a transition request, if one exists
        return transition_request

    @staticmethod
    def handle_collectible(player, collectible):

        if collectible.collected:
            return

        collectible.collected = True

        player.add_score(collectible.value)

        print(f"Collected item worth {collectible.value} points!")

    @staticmethod
    def handle_hazard(player, hazard):

        player.take_damage(hazard.damage)