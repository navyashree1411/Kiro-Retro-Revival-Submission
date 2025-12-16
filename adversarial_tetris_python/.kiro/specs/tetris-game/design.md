# Design Document

## Overview

This design document outlines the technical implementation for a foundational Tetris game using Python and Pygame. The system consists of two primary modules: `tetromino.py` containing the Tetromino class for piece management, and `game.py` containing the Game class for board operations and game logic. The design emphasizes clean separation of concerns, robust data structures, and efficient algorithms for core Tetris mechanics.

## Architecture

The system follows a modular architecture with clear separation between piece logic and game board management:

```
tetris-game/
├── tetromino.py    # Tetromino class and piece definitions
└── game.py         # Game class and board operations
```

### Component Interaction
- The Tetromino class operates independently, managing piece shapes, rotations, and colors
- The Game class uses Tetromino instances to perform collision detection and board placement
- Both classes maintain their own state without tight coupling

## Components and Interfaces

### Tetromino Class (tetromino.py)
**Purpose:** Manages individual tetromino pieces, their shapes, rotations, and visual properties.

**Key Methods:**
- `__init__(piece_type)`: Initialize with one of seven piece types
- `rotate()`: Advance to next rotation state
- `get_shape()`: Return current 2D array representation
- `get_color()`: Return RGB color tuple for the piece
- `reset_rotation()`: Reset to initial rotation state

**Data Storage:**
- Static class-level dictionaries for shapes and colors
- Instance variables for current piece type and rotation state

### Game Class (game.py)
**Purpose:** Manages the game board, collision detection, and line clearing operations.

**Key Methods:**
- `__init__()`: Initialize 10x20 game board
- `is_valid_position(tetromino, x, y)`: Check if placement is valid
- `place_piece(tetromino, x, y)`: Add piece to board permanently
- `check_for_line_clear()`: Identify and remove completed lines
- `get_board()`: Return current board state

**Data Storage:**
- 2D list representing the 10x20 game board
- Each cell contains either 0 (empty) or color value (occupied)

## Data Models

### Tetromino Shape Representation
Each piece type stores four rotation states as 2D arrays:
```python
SHAPES = {
    'I': [
        [[1, 1, 1, 1]],                    # 0°
        [[1], [1], [1], [1]],              # 90°
        [[1, 1, 1, 1]],                    # 180°
        [[1], [1], [1], [1]]               # 270°
    ],
    # ... other pieces
}
```

### Color Mapping
Standard Tetris colors mapped to RGB values:
```python
COLORS = {
    'I': (0, 255, 255),    # Cyan
    'O': (255, 255, 0),    # Yellow
    'T': (128, 0, 128),    # Purple
    'S': (0, 255, 0),      # Green
    'Z': (255, 0, 0),      # Red
    'J': (0, 0, 255),      # Blue
    'L': (255, 165, 0)     # Orange
}
```

### Game Board Structure
- 2D list with dimensions [20][10] (height x width)
- Each cell contains integer: 0 for empty, color code for occupied
- Coordinate system: (0,0) at top-left, (9,19) at bottom-right

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property Reflection

After reviewing all properties identified in the prework, several can be consolidated to eliminate redundancy:

- Properties 1.2, 6.1, 6.3, 6.4, and 6.5 all test color consistency and can be combined into one comprehensive color property
- Properties 1.3 and 1.5 both test rotation behavior and can be combined
- Properties 3.1, 3.2, 3.3, 3.4, and 3.5 all test collision detection and can be consolidated
- Properties 5.1, 5.2, 5.3, and 5.5 all test shape data format and can be combined

### Correctness Properties

Property 1: Tetromino instantiation supports all piece types
*For any* piece type from the set {I, O, T, S, Z, J, L}, creating a Tetromino with that type should succeed and return a valid instance
**Validates: Requirements 1.1**

Property 2: Tetromino color consistency
*For any* piece type, the assigned color should match standard Tetris conventions and remain consistent across all instances of that type
**Validates: Requirements 1.2, 6.1, 6.3, 6.4, 6.5**

Property 3: Tetromino rotation cycle
*For any* tetromino, rotating four times should return to the original rotation state, and each rotation should advance to the next state in sequence
**Validates: Requirements 1.3, 1.5**

Property 4: Shape data format consistency
*For any* tetromino and rotation state, the shape data should be a 2D array containing only 0s and 1s, with exactly four 1s representing the piece squares
**Validates: Requirements 1.4, 5.1, 5.2, 5.3, 5.5**

Property 5: Game board initialization
*For any* new Game instance, the board should be exactly 10x20 dimensions with all cells initially empty (value 0)
**Validates: Requirements 2.1**

Property 6: Board access and modification
*For any* valid board position (x,y) where 0≤x<10 and 0≤y<20, the system should allow reading and writing cell values
**Validates: Requirements 2.2**

Property 7: Piece placement updates board
*For any* tetromino placed at a valid position, the board cells corresponding to the piece's shape should be updated with the piece's color
**Validates: Requirements 2.3**

Property 8: Collision detection comprehensive
*For any* tetromino at any position and rotation, collision detection should correctly identify overlaps with existing pieces, board boundaries, and consider all four squares of the piece shape without modifying game state
**Validates: Requirements 3.1, 3.2, 3.3, 3.4, 3.5**

Property 9: Line clearing identification
*For any* game board state, rows that are completely filled (all 10 cells non-zero) should be identified as ready for clearing
**Validates: Requirements 4.1**

Property 10: Line clearing execution
*For any* board with completed lines, executing line clear should remove those lines, move rows above downward by the correct amount, and return the accurate count of cleared lines
**Validates: Requirements 4.2, 4.3, 4.4, 4.5**

Property 11: Boundary enforcement
*For any* position outside the valid 10x20 grid bounds, the system should reject the position and prevent operations beyond board limits
**Validates: Requirements 2.5**

Property 12: Color format compatibility
*For any* tetromino color, the RGB values should be tuples of three integers in the range 0-255, compatible with Pygame rendering
**Validates: Requirements 6.2**

## Error Handling

### Tetromino Class Error Handling
- Invalid piece types should raise ValueError with descriptive message
- Rotation operations should handle edge cases gracefully
- Shape data access should validate rotation state bounds

### Game Class Error Handling
- Board access should validate coordinate bounds
- Collision detection should handle edge cases at board boundaries
- Line clearing should handle empty boards and boards with no complete lines
- Piece placement should validate position before modification

## Testing Strategy

### Dual Testing Approach
The system will use both unit testing and property-based testing to ensure comprehensive coverage:

- **Unit tests** verify specific examples, edge cases, and error conditions
- **Property tests** verify universal properties that should hold across all inputs
- Together they provide comprehensive coverage: unit tests catch concrete bugs, property tests verify general correctness

### Property-Based Testing Framework
- **Library**: Hypothesis for Python will be used for property-based testing
- **Configuration**: Each property-based test will run a minimum of 100 iterations
- **Tagging**: Each property-based test will include a comment with the format: `**Feature: tetris-game, Property {number}: {property_text}**`
- **Implementation**: Each correctness property will be implemented by a single property-based test

### Unit Testing Approach
Unit tests will focus on:
- Specific examples demonstrating correct behavior for each piece type
- Edge cases like board boundaries and rotation limits
- Error conditions and invalid inputs
- Integration between Tetromino and Game classes

### Test Coverage Requirements
- All public methods must have corresponding unit tests
- All correctness properties must have property-based test implementations
- Error handling paths must be tested with appropriate invalid inputs
- Integration points between classes must be validated