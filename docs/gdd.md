# Janitor's Lab Adventure

## Game Overview

- Genre: Text adventure
- Subgenre: Metroidvania
- Platform: PC
- Mode: Single-Player
- Interface: Terminal
- Languages: English, Russian

## High concept

A retro text adventure with metroidvania elements.
After an accident at an underground recearch facility, a janitor must explore the facility, find useful itesm, unlock new paths and reach the surface.

## Story

The player is a janitor working at an underground research facility.

During a routine shift on the lowest floor, an accident occurs. The power goes out, communication is lost, and parts of the facility become dangerous.

Mutated creatures begin to appear throughout the facility.
Some employees survive and can be encountered during exploration.

The janitor must find useful equipment, overcome obstacles, survive the aftermath of the accindent and reach the surface.

## Design Pillars

### Exploration

Explore the interconnected world, discover hidden areas, and return to previously visited rooms.

### Progression

Find items and tools that unlock new paths and provide new ways to interact with the world.

### Survival

Survive dangerous creatures and overcome the consequences of the accident.

### Discovery

Learn about the facility and the accident through exploration, documents, and conversations with survivors.

## Core Gameplay

The player explores the facility by moving between interconnected rooms and interacting with the environment.

### Core Gameplay Loop

1. Explore rooms
2. Discover iems, obstacles and information.
3. Find ways to overcome obstacles
4. Unlock new paths
5. Continue exploring

Previously visited rooms may offer new opportunities after the player finds new items or tools.

The main goal is to reach the surface.

## Game Mechanics

### Movements

The player moves between connected rooms and floors typing actions to the terminal.

### Exploration

The player examines rooms, objeects and the environment to discover items, information and hidden paths.

### Inventory

The player can collect, carry, and use items.

### Item-based progression

Items and tools unlock new areas and provide new ways to interact with the environment.

### Interaction

The player can interact with objects, doors, equipment, and ohe elements of the envionment.

### NPCs

The player can meet and talk to other survirors.

### Enemies

The player encounters mutated creatures throughout the facility.

### Survival

The player must overcome environmental dangers and survive enemy encounters.

## World Design

The facility consists of multiple floors with interconnected rooms, hidden areas and locked paths.

The player gradually unlocks new areas by finding items, using tools, and interacting with the environment.

Previously visited areas may contain secrets and new paths.

### Level B7

The lowest known floor of the research facility.

The player starts here after the accident.

#### Storage room

The player's starting room.

**Room Description**:

A sall room filled with cleaning upplies and worn equipment.
Your cleaning cart stands beside a shelf.
A dim emergency light flickers above the door.

**Exits**:

- North: Service Hall

#### Service Hall

A corridor connecing the storage room and the elevator hall.

**Room Description**:

A narrow concrete corridor. The ventilation has stopped,
and the air feels unusually warm.
Somewhere behind the walls, you hear a faint metallic noise.

**Exits**:

- South: Storage Room
- East: Elevator Hall

#### Elevator Hall

A room containing an elevator that connects different floors.

**Room Description**:

Heavy elevator doors stand closed.
The control panel is dark.
The floor indicator still reads B7.

**Exits**:

- West: Service Hall

## Player Commands

The player interacts with the game by entering text commands.
Commands support full names and short aliases.

| Command | Alias | Action |
| --- | --- | --- |
| north | n | Move north |
| south | s | Move south |
| east | e | Move east |
| west | w | Move west |
| look | l | View the current room |
| help | h | Show available commands |
| quit | q | Exit the game |

### Command rules

- Command are case-insensitive.
- Invalid commands display and error message.
- Unavailable movement does not change the player's location.
- The game displays room information after successful movement.
- The player can quit at any time.
