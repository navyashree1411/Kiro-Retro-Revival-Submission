# Requirements Document

## Introduction

This document specifies the requirements for a foundational Tetris game implementation using Python and Pygame. The system shall provide the core game mechanics including tetromino piece management, game board operations, collision detection, and line clearing functionality. The implementation focuses on creating robust foundational classes that can support a complete Tetris game experience.

## Glossary

- **Tetris_Game**: The main game system that manages all game state and operations
- **Tetromino**: A geometric shape composed of four connected squares, representing the falling pieces in Tetris
- **Game_Board**: A 10x20 grid that represents the playing field where tetrominoes fall and accumulate
- **Rotation_State**: One of four possible orientations (0°, 90°, 180°, 270°) that a tetromino can have
- **Line_Clear**: The removal of completely filled horizontal rows from the game board
- **Collision_Detection**: The process of determining if a tetromino placement would overlap with existing pieces or boundaries
- **Pygame**: The Python library used for graphics and game development

## Requirements

### Requirement 1

**User Story:** As a game developer, I want a Tetromino class that defines all seven standard Tetris pieces, so that I can create and manipulate game pieces with proper shapes, colors, and rotations.

#### Acceptance Criteria

1. WHEN the Tetromino class is instantiated THEN the system SHALL support all seven standard piece types (I, O, T, S, Z, J, L)
2. WHEN a tetromino is created THEN the system SHALL assign the correct color for each piece type according to standard Tetris conventions
3. WHEN a tetromino rotation is requested THEN the system SHALL provide access to all four rotation states for each piece
4. WHEN tetromino shape data is accessed THEN the system SHALL return the correct 2D array representation for the current rotation state
5. WHEN a tetromino is rotated THEN the system SHALL update to the next rotation state in sequence

### Requirement 2

**User Story:** As a game developer, I want a Game class that manages the game board state, so that I can track piece positions and maintain the playing field.

#### Acceptance Criteria

1. WHEN the Game class is initialized THEN the system SHALL create a 10x20 grid representing the game board
2. WHEN the game board is accessed THEN the system SHALL provide methods to query and modify grid cell states
3. WHEN a tetromino is placed on the board THEN the system SHALL update the corresponding grid cells with the piece data
4. WHEN the game board state changes THEN the system SHALL maintain data integrity across all grid operations
5. WHEN board boundaries are checked THEN the system SHALL enforce the 10-column by 20-row constraints

### Requirement 3

**User Story:** As a game developer, I want collision detection functionality, so that I can prevent invalid tetromino placements and movements.

#### Acceptance Criteria

1. WHEN a tetromino position is validated THEN the system SHALL detect collisions with existing pieces on the board
2. WHEN a tetromino reaches board boundaries THEN the system SHALL prevent movement beyond the 10x20 grid limits
3. WHEN collision detection is performed THEN the system SHALL check all four squares of the tetromino shape
4. WHEN a collision is detected THEN the system SHALL return appropriate feedback without modifying game state
5. WHEN validating tetromino placement THEN the system SHALL consider the current rotation state of the piece

### Requirement 4

**User Story:** As a game developer, I want line clearing functionality, so that I can remove completed rows and update the game board accordingly.

#### Acceptance Criteria

1. WHEN a horizontal row is completely filled THEN the system SHALL identify it as ready for clearing
2. WHEN line clearing is executed THEN the system SHALL remove all completed rows from the game board
3. WHEN rows are cleared THEN the system SHALL move all rows above the cleared lines downward by the appropriate number of positions
4. WHEN multiple lines are cleared simultaneously THEN the system SHALL handle the removal and shifting correctly
5. WHEN line clearing is complete THEN the system SHALL return the number of lines that were cleared

### Requirement 5

**User Story:** As a game developer, I want proper data structures for tetromino shapes, so that I can accurately represent and manipulate piece geometries.

#### Acceptance Criteria

1. WHEN tetromino shape data is stored THEN the system SHALL use 2D arrays to represent piece configurations
2. WHEN rotation data is accessed THEN the system SHALL provide all four rotation states as separate 2D arrays
3. WHEN shape data is retrieved THEN the system SHALL return arrays where 1 represents filled squares and 0 represents empty spaces
4. WHEN piece dimensions are calculated THEN the system SHALL handle different bounding box sizes for different pieces
5. WHEN shape data is validated THEN the system SHALL ensure each tetromino contains exactly four connected squares

### Requirement 6

**User Story:** As a game developer, I want color management for tetrominoes, so that I can visually distinguish different piece types.

#### Acceptance Criteria

1. WHEN a tetromino type is specified THEN the system SHALL assign the standard color (I=cyan, O=yellow, T=purple, S=green, Z=red, J=blue, L=orange)
2. WHEN color data is accessed THEN the system SHALL return RGB color values compatible with Pygame
3. WHEN rendering tetrominoes THEN the system SHALL provide consistent color mapping across all game operations
4. WHEN color information is stored THEN the system SHALL maintain the association between piece type and color
5. WHEN multiple pieces of the same type exist THEN the system SHALL ensure they all use the same color