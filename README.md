# Platform Game Adventure
An application built from Platform_Game

## Project Overview

**Platform Game Adventure** is a 2D adventure-style platformer developed using Python and Pygame.

The purpose of this project is to create a complete, playable game using a previously developed custom platformer engine as its foundation.

Unlike the original engine project, which focused on building reusable systems and establishing the underlying architecture, this project focuses on implementing actual gameplay, level progression, player objectives, and interactive environments.

The game will be developed incrementally, with additional features introduced and tested as needed.

## Project Goals

The primary objective is to develop a functional adventure-style platformer that provides an enjoyable and cohesive gameplay experience.

Development goals include:

- Create a playable character with responsive movement and controls.
- Design interconnected or sequential levels with meaningful objectives.
- Introduce enemies, obstacles, collectibles, and environmental interactions.
- Implement player health, damage, death, and respawning mechanics.
- Develop game-state management, including menus, pausing, and game-over functionality.
- Introduce graphics, animations, sound effects, and music.
- Establish level progression and completion conditions.
- Maintain reliable performance and consistent gameplay behavior.
- Produce a complete, playable game.

## Development Foundation

This project is based on a custom 2D platformer engine developed separately in Python using Pygame.

The original engine provides the foundation for the game's core functionality, including:

- Main game loop and delta-time management
- Player movement and input handling
- Gravity, jumping, and collision detection
- Camera tracking and world boundaries
- JSON-based level loading and management
- Entity creation through a registry-based factory
- Collectible and hazard interactions
- Player scoring and health management
- Damage cooldowns and death detection
- Automated testing of gameplay systems

These systems will be adapted and extended as necessary to support the requirements of the game.

The original engine will remain a separate project. Improvements that provide general-purpose functionality may also be incorporated into the original codebase.

## Development Approach

Development will follow an incremental, sprint-based approach.

Each sprint will focus on a specific feature or group of related features.

New functionality will be implemented, tested, and integrated with existing systems before proceeding to the next stage.

The project will prioritize:

- Modular and maintainable code
- Reusable systems where practical
- Separation of engine functionality and game-specific behavior
- Incremental development and testing
- Clear documentation
- Version control using Git

## Planned Features

The following features are planned for future development.

### Gameplay

- Player movement and platforming challenges
- Collectible items and rewards
- Environmental hazards
- Enemies and combat mechanics
- Health and recovery systems
- Player death and respawning
- Level objectives and progression

### Game Systems

- Main menu and pause functionality
- Game-over and restart functionality
- Heads-up display (HUD)
- Animation and sprite management
- Audio and music playback
- Enemy behavior and basic artificial intelligence
- Level transitions and checkpoints

### World Design

- Multiple playable levels
- Distinct environments
- Interactive objects
- Exploration and platforming challenges
- Increasing gameplay difficulty
- Defined objectives and completion conditions

Additional features may be introduced as development progresses.

## Current Development Status

**Status: Early Development**

The initial project structure and core gameplay systems have been inherited from the original platformer engine.

Development is now transitioning toward creating a complete adventure-style platformer.

The immediate priorities are establishing the game's design, implementing game-state management, and developing the first playable level.

## Technology

**Programming Language:** Python

**Game Framework:** Pygame

**Development Environment:** PyCharm / Ubuntu Linux

**Version Control:** Git

## Testing

The project includes automated tests inherited from the original engine.

Tests can be executed from the project root using:

```bash
python -m unittest discover -s tests -v
```

Additional tests will be introduced as new gameplay features are implemented.

## Running the Game

From the project root, execute:

```bash
python main.py
```

Python and Pygame must be installed in the active environment.

## Project Scope

This project is intended to produce a complete, playable 2D adventure platformer.

The underlying engine will continue to evolve where necessary, but development decisions will primarily be driven by the requirements of the game.

The game's specific setting, characters, story, and visual direction will be determined during development.

## Future Development

The initial development phase will focus on transforming the existing engine demonstration into a playable game.

Subsequent phases will introduce additional gameplay mechanics, content, visual improvements, and overall polish.

The project will be considered complete when it provides a functional and cohesive gameplay experience with a defined beginning, progression system, and ending.