# Platform Game Adventure

A 2D adventure platformer developed in Python using Pygame.

**Development Status:** Active Development  
**Current Focus:** Gameplay Development and Level Design  
**Development Model:** Incremental / Agile

## 1. Project Overview

**Platform Game Adventure** is a 2D adventure-style platformer built using a custom Python and Pygame game engine.

The project builds upon the separately developed **Platform_Game** engine, which established the core architecture for player movement, physics, collision detection, entity management, and level loading.

While the original project focused on developing reusable game systems, Platform Game Adventure focuses on applying those systems to create a complete, playable game.

Development is incremental and guided by gameplay requirements. Features are introduced, tested, and refined as the game evolves.

The game's setting, characters, story, and visual direction have not yet been finalized.

## 2. Project Objectives

The primary objective is to develop a functional, cohesive, and enjoyable 2D adventure platformer.

Key objectives include:

- Develop responsive and consistent player controls.
- Create engaging platforming challenges and interactive environments.
- Design multiple playable levels with progression between them.
- Implement collectibles, hazards, enemies, and other gameplay mechanics.
- Establish meaningful objectives and completion conditions.
- Develop reliable health, damage, death, and restart systems.
- Introduce graphics, animations, audio, and user interfaces.
- Maintain modular, maintainable, and extensible code.
- Test gameplay systems throughout development.
- Produce a complete game with a defined beginning, progression, and ending.

These objectives may evolve as development progresses.

## 3. Technology

| Component | Technology |
|---|---|
| Programming Language | Python |
| Game Framework | Pygame |
| Development Environment | PyCharm |
| Operating System | Ubuntu Linux |
| Version Control | Git |
| Level Configuration | JSON |
| Automated Testing | Python unittest |

The project uses a custom game engine rather than a commercial game development engine.

## 4. Getting Started

### Requirements

- Python 3
- Pygame
- A compatible operating system

### Running the Game

From the project root directory:

```bash
python main.py
```

Ensure that Python and Pygame are installed in the active environment.

### Controls

| Input | Action |
|---|---|
| A / D | Move horizontally |
| W / S | Additional movement input where applicable |
| Jump Key | Jump |
| P | Toggle real-time debug overlay |
| N | Advance to the next level (development shortcut) |

### Game Over Menu

| Input | Action |
|---|---|
| W / Up Arrow | Move selection upward |
| S / Down Arrow | Move selection downward |
| Enter | Confirm selection |
| Mouse Click | Select an option |

When the player dies, the Game Over screen presents two options:

**YES:** Restart the current level.

**NO:** Exit the game.

The development shortcut for switching levels may be removed or replaced as the game approaches completion.

## 5. Current Features

The following systems have been implemented.

### Player Systems

- Horizontal movement
- Jumping and gravity
- Grounded-state detection
- Health management
- Damage handling and cooldowns
- Player death detection
- Restart functionality

### Physics and Collision

- Delta-time-based movement
- Solid platform collision
- Horizontal world boundaries
- Upper world boundary
- Lower world death detection

**Note:** Upper boundary behavior has been manually verified. Lower boundary death detection has been implemented but awaits testing with actual pits.

### Level Management

- JSON-based level configuration
- Multiple registered levels
- Level loading and switching
- Configurable level transitions
- Destination-specific player spawn positions
- Camera tracking and world dimension updates

### Entity and Interaction Systems

- Registry-based entity creation
- Collectible entities
- Hazard entities
- Level transition entities
- Collision-based interaction detection
- Collectible scoring
- Damage interactions

### User Interface

- Game Over screen
- Restart and exit options
- Keyboard and mouse menu navigation
- Real-time debug overlay

### Debugging Tools

The debug overlay can be toggled using the **P** key.

It provides real-time information including:

- Current level
- Player world coordinates
- Horizontal and vertical velocity
- Grounded state
- Health
- Alive/dead state
- Frame rate
- Active entity count

These tools assist with gameplay testing, level construction, and troubleshooting.

## 6. Project Architecture

The project uses a modular architecture that separates gameplay systems into distinct components.

### Core Components

| Component | Responsibility |
|---|---|
| Game | Main loop, gameplay coordination, and state handling |
| Renderer | Drawing game entities |
| Input Handler | Processing player input |
| Camera | Viewport tracking and positioning |
| Collision System | Movement and collision resolution |
| Level Manager | Loading and switching levels |
| Entity Factory | Creating entities from configuration data |
| Interaction Detector | Identifying overlapping entities |
| Interaction Handler | Processing gameplay interactions |
| Debug Overlay | Displaying development information |
| Game Over Screen | Rendering and handling the Game Over menu |

### Architecture Principles

Development follows several guiding principles:

1. **Modularity:** Systems should have clearly defined responsibilities.
2. **Maintainability:** Code should remain understandable and reasonably easy to modify.
3. **Extensibility:** New functionality should integrate with existing systems where practical.
4. **Separation of Concerns:** Game-specific behavior should remain distinct from general-purpose engine functionality.
5. **Incremental Development:** Features should be implemented and validated in manageable stages.
6. **Practical Optimization:** Performance improvements should address demonstrated needs rather than speculative requirements.

The original engine remains a separate project.

General-purpose improvements developed during game production may be incorporated into the original engine when appropriate.

## 7. Development Workflow

Development follows a flexible, sprint-based approach inspired by Agile software development.

Each sprint focuses on a specific feature, gameplay system, or development objective.

### Development Cycle

1. Identify a gameplay requirement or development objective.
2. Define the expected behavior and acceptance criteria.
3. Implement the necessary functionality.
4. Test the implementation.
5. Resolve identified problems.
6. Integrate the completed functionality.
7. Document meaningful changes.
8. Reassess priorities before beginning the next task.

### Development Guidelines

- Prioritize playable functionality.
- Avoid unnecessary complexity.
- Reuse existing systems where practical.
- Maintain compatibility with established gameplay systems.
- Introduce automated tests for appropriate functionality.
- Use Git to preserve development milestones.
- Refactor code when necessary to support maintainability.
- Allow development priorities to change based on testing and gameplay needs.

Sprints are intended to organize development rather than impose rigid schedules.

## 8. Development Roadmap

The roadmap identifies current priorities and potential future development.

It is subject to change as the project evolves.

### Phase 1: Gameplay Foundation

**Status: Substantially Implemented**

Objectives:

- Establish player movement and jumping.
- Implement physics and collision handling.
- Support multiple levels.
- Implement entity interactions.
- Establish health and damage systems.
- Implement world boundaries.
- Introduce level transitions.
- Develop debugging tools.
- Implement Game Over and restart functionality.

Remaining work includes additional testing, refinement, and resolving any identified issues.

### Phase 2: Playable Level Development

**Status: Current Priority**

Objectives:

- Design a complete first level.
- Establish a logical starting area.
- Create platforming challenges.
- Position collectibles and environmental hazards.
- Introduce meaningful level objectives.
- Establish level completion conditions.
- Connect gameplay progression between levels.
- Test level difficulty and player experience.

**Completion Criteria:**

The first level should be playable from beginning to end, using the existing gameplay systems to provide a coherent experience.

### Phase 3: Gameplay Expansion

**Status: Planned**

Potential features:

- Enemy entities
- Enemy movement and behavior
- Combat mechanics
- Additional environmental hazards
- Interactive objects
- Checkpoints
- Additional player abilities
- More complex level progression
- Additional playable levels

Features will be prioritized according to gameplay requirements.

### Phase 4: Presentation and Interface

**Status: Planned**

Potential features:

- Character sprites
- Animation systems
- Environment graphics
- Sound effects
- Background music
- Main menu
- Pause menu
- Heads-up display
- Improved Game Over presentation

Presentation improvements may be introduced earlier when they support gameplay development.

### Phase 5: Testing and Polish

**Status: Future Development**

Objectives:

- Expand automated test coverage.
- Resolve remaining gameplay defects.
- Improve consistency and responsiveness.
- Refine level difficulty.
- Evaluate performance.
- Improve user experience.
- Finalize progression and completion conditions.
- Prepare a playable release.

These phases represent general development priorities rather than fixed deadlines.

## 9. Current Sprint

### Objective: Develop a Complete First Level

The immediate development objective is to transform the existing test environment into a functional platforming level.

### Planned Tasks

- [ ] Establish the level's starting area.
- [ ] Design platform placement and traversal challenges.
- [ ] Position collectibles.
- [ ] Incorporate environmental hazards.
- [ ] Test jump distances and platform accessibility.
- [ ] Verify level transition behavior.
- [ ] Test Game Over and restart behavior during normal gameplay.
- [ ] Refine level layout based on testing.

### Acceptance Criteria

The sprint will be considered complete when:

- The player can navigate the level using established controls.
- Platforms and environmental objects behave as expected.
- Collectibles and hazards function correctly.
- Death and restart behavior operate reliably.
- The player can reach the level exit.
- No known critical defects prevent level completion.

Additional tasks may be introduced as necessary.

## 10. Product Backlog

The following items are potential development tasks that have not yet been assigned to a specific sprint.

| Feature | Priority | Status |
|---|---|---|
| Complete Level 1 | High | In Progress |
| Validate pitfall death behavior | Medium | Pending |
| Expand automated test coverage | Medium | Ongoing |
| Introduce enemy entities | TBD | Planned |
| Implement combat mechanics | TBD | Planned |
| Add checkpoints | TBD | Planned |
| Develop character sprites | TBD | Planned |
| Implement animations | TBD | Planned |
| Add sound effects and music | TBD | Planned |
| Implement main menu | TBD | Planned |
| Implement pause functionality | TBD | Planned |
| Add additional levels | TBD | Planned |
| Implement game completion conditions | TBD | Planned |

Priorities will be assigned or adjusted as development requirements become clearer.

Items may be added, modified, deferred, or removed.

## 11. Testing

The project includes automated tests inherited from the original platformer engine.

Tests can be executed from the project root using:

```bash
python -m unittest discover -s tests -v
```

### Testing Strategy

Testing includes:

**Automated Testing**

- Validate individual gameplay systems.
- Verify expected interactions.
- Detect regressions after code changes.
- Expand coverage as new features are introduced.

**Manual Testing**

- Evaluate player movement and responsiveness.
- Verify platform collisions and world boundaries.
- Test collectible and hazard behavior.
- Confirm level transitions.
- Validate death and restart functionality.
- Assess level accessibility and difficulty.

Automated tests supplement rather than replace manual gameplay testing.

### Known Testing Limitations

- Pitfall death behavior requires testing with actual level geometry.
- New gameplay features may require additional automated tests.
- Full gameplay balancing has not yet been performed.

## 12. Known Issues and Limitations

The project remains under active development.

Current limitations include:

- Levels are primarily development environments rather than finalized gameplay content.
- Final visual assets and animations have not been implemented.
- Audio systems have not yet been incorporated.
- Enemy behavior and combat systems remain undeveloped.
- The Game Over screen currently provides basic restart and exit functionality.
- Final game objectives and progression mechanics have not been established.

This section will be updated as development continues.

## 13. Development Milestones

### Original Engine Foundation

Completed development of the reusable platformer engine, including:

- Core game loop
- Physics and collisions
- Player movement
- Camera management
- Level loading
- Entity interactions
- Health and scoring
- Automated tests

### Adventure Game Development

Implemented or integrated:

- Horizontal world boundaries
- Vertical world boundaries
- Configurable level transitions
- Transition locking
- Real-time debug overlay
- Game Over screen
- Restart functionality

The current development focus is shifting from infrastructure toward playable game content.

## 14. Project Completion Criteria

The project will be considered complete when it provides:

- A playable beginning.
- Functional gameplay mechanics.
- Meaningful progression.
- Multiple connected or sequential gameplay environments.
- A defined completion condition.
- Reliable death and restart behavior.
- Appropriate visual and audio presentation.
- Acceptable performance and stability.
- No known critical gameplay defects.

The final scope may be adjusted based on development priorities and practical constraints.

---

## Development Philosophy

**Build functional systems, test them, and improve them as requirements become clearer.**

The purpose of this project is not simply to demonstrate a collection of game mechanics, but to combine those mechanics into a cohesive, playable experience.

Development will prioritize practical implementation, experimentation, and continuous improvement over unnecessary complexity or rigid planning.