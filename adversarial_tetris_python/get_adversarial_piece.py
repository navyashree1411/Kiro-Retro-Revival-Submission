def calculate_badness_score(grid, rows=20, cols=10):
    """
    Calculate the badness score for a Tetris grid that an Adversarial AI will maximize.
    """
    # Calculate column heights
    column_heights = []
    for col in range(cols):
        height = 0
        for row in range(rows):
            if grid[row][col] != 0:  # Non-empty cell found
                height = rows - row  # Height from bottom
                break
        column_heights.append(height)
    
    # Feature 1: Aggregate Height
    aggregate_height = sum(column_heights)
    
    # Feature 2: Holes - empty cells with occupied cells above them
    holes = 0
    for col in range(cols):
        found_occupied = False
        for row in range(rows):
            if grid[row][col] != 0:
                found_occupied = True
            elif found_occupied and grid[row][col] == 0:
                holes += 1
    
    # Feature 3: Bumpiness - absolute height differences between adjacent columns
    bumpiness = 0
    for col in range(cols - 1):
        bumpiness += abs(column_heights[col] - column_heights[col + 1])
    
    # Weighted sum (weights chosen to make the AI adversarial)
    aggregate_height_weight = 0.5
    holes_weight = 0.35
    bumpiness_weight = 0.18
    
    badness_score = (
        aggregate_height_weight * aggregate_height +
        holes_weight * holes +
        bumpiness_weight * bumpiness
    )
    
    return int(badness_score)


def get_adversarial_piece(current_grid, piece_shapes):
    """
    Implement Adversarial Search algorithm to select the piece type that maximizes badness score.
    
    This function simulates all possible placements for each piece type and selects the one
    that results in the highest (worst for player) badness score.
    
    Args:
        current_grid: 2D list representing the current Tetris board state
        piece_shapes: List of all 7 Tetromino types (e.g., ['I', 'O', 'T', 'S', 'Z', 'J', 'L'])
    
    Returns:
        str: The piece type that leads to the maximum badness score
    """
    
    max_badness_score = -1
    worst_piece_type = None
    
    # Simulation Loop: Iterate through all piece types
    for piece_type in piece_shapes:
        
        # Get all rotations for this piece type (assume 4 rotations: 0, 90, 180, 270 degrees)
        for rotation in range(4):
            
            # Get the shape matrix for this piece and rotation
            # Assume get_piece_shape(piece_type, rotation) returns the 2D shape array
            piece_shape = get_piece_shape(piece_type, rotation)
            
            # Try all valid horizontal placements
            grid_width = len(current_grid[0])
            piece_width = len(piece_shape[0])
            
            # Iterate through all possible horizontal positions
            for x_position in range(grid_width - piece_width + 1):
                
                # Check if this placement is valid (no collisions)
                if is_valid_placement(current_grid, piece_shape, x_position):
                    
                    # Simulate dropping the piece to find final position
                    final_y = simulate_drop(current_grid, piece_shape, x_position)
                    
                    # Create a copy of the grid with the piece placed
                    simulated_grid = place_piece_on_grid(current_grid, piece_shape, x_position, final_y)
                    
                    # Evaluation: Calculate badness score for this placement
                    badness_score = calculate_badness_score(simulated_grid)
                    
                    # Selection: Track the piece that gives maximum badness
                    if badness_score > max_badness_score:
                        max_badness_score = badness_score
                        worst_piece_type = piece_type
    
    return worst_piece_type


# Helper function implementations
def get_piece_shape(piece_type, rotation):
    """
    Returns the 2D shape array for a given piece type and rotation.
    """
    # Define all 7 Tetris pieces with their 4 rotation states
    shapes = {
        'I': [
            [[1, 1, 1, 1]],                    # 0°
            [[1], [1], [1], [1]],              # 90°
            [[1, 1, 1, 1]],                    # 180°
            [[1], [1], [1], [1]]               # 270°
        ],
        'O': [
            [[1, 1], [1, 1]],                  # 0°
            [[1, 1], [1, 1]],                  # 90°
            [[1, 1], [1, 1]],                  # 180°
            [[1, 1], [1, 1]]                   # 270°
        ],
        'T': [
            [[0, 1, 0], [1, 1, 1]],            # 0°
            [[1, 0], [1, 1], [1, 0]],          # 90°
            [[1, 1, 1], [0, 1, 0]],            # 180°
            [[0, 1], [1, 1], [0, 1]]           # 270°
        ],
        'S': [
            [[0, 1, 1], [1, 1, 0]],            # 0°
            [[1, 0], [1, 1], [0, 1]],          # 90°
            [[0, 1, 1], [1, 1, 0]],            # 180°
            [[1, 0], [1, 1], [0, 1]]           # 270°
        ],
        'Z': [
            [[1, 1, 0], [0, 1, 1]],            # 0°
            [[0, 1], [1, 1], [1, 0]],          # 90°
            [[1, 1, 0], [0, 1, 1]],            # 180°
            [[0, 1], [1, 1], [1, 0]]           # 270°
        ],
        'J': [
            [[1, 0, 0], [1, 1, 1]],            # 0°
            [[1, 1], [1, 0], [1, 0]],          # 90°
            [[1, 1, 1], [0, 0, 1]],            # 180°
            [[0, 1], [0, 1], [1, 1]]           # 270°
        ],
        'L': [
            [[0, 0, 1], [1, 1, 1]],            # 0°
            [[1, 0], [1, 0], [1, 1]],          # 90°
            [[1, 1, 1], [1, 0, 0]],            # 180°
            [[1, 1], [0, 1], [0, 1]]           # 270°
        ]
    }
    
    return shapes[piece_type][rotation % 4]


def is_valid_placement(grid, piece_shape, x_position):
    """
    Check if placing a piece at the given x position would be valid (no collisions).
    Only checks horizontal bounds - vertical collision will be handled by simulate_drop.
    """
    grid_height = len(grid)
    grid_width = len(grid[0])
    piece_height = len(piece_shape)
    piece_width = len(piece_shape[0])
    
    # Check horizontal bounds
    if x_position < 0 or x_position + piece_width > grid_width:
        return False
    
    # Check if piece can fit at the top of the grid (basic collision check)
    for py in range(piece_height):
        for px in range(piece_width):
            if piece_shape[py][px] == 1:
                grid_x = x_position + px
                grid_y = py
                
                # Check if this would immediately collide at the top
                if grid_y < grid_height and grid[grid_y][grid_x] != 0:
                    return False
    
    return True


def simulate_drop(grid, piece_shape, x_position):
    """
    Simulate dropping a piece from the top to find its final resting position.
    Returns the final y coordinate where the piece would land.
    """
    grid_height = len(grid)
    piece_height = len(piece_shape)
    piece_width = len(piece_shape[0])
    
    # Start from the top and move down until collision
    for y in range(grid_height - piece_height + 1):
        # Check if piece would collide at this position
        collision = False
        for py in range(piece_height):
            for px in range(piece_width):
                if piece_shape[py][px] == 1:
                    grid_x = x_position + px
                    grid_y = y + py
                    
                    # Check collision with existing pieces
                    if grid_y >= grid_height or grid[grid_y][grid_x] != 0:
                        collision = True
                        break
            if collision:
                break
        
        if collision:
            return y - 1  # Return the last valid position
    
    # If no collision found, piece lands at the bottom
    return grid_height - piece_height


def place_piece_on_grid(grid, piece_shape, x_position, y_position):
    """
    Create a copy of the grid with the piece placed at the specified position.
    Returns a new grid state without modifying the original.
    """
    import copy
    
    # Create a deep copy of the grid
    new_grid = copy.deepcopy(grid)
    
    piece_height = len(piece_shape)
    piece_width = len(piece_shape[0])
    
    # Place the piece on the new grid
    for py in range(piece_height):
        for px in range(piece_width):
            if piece_shape[py][px] == 1:
                grid_x = x_position + px
                grid_y = y_position + py
                
                # Ensure we're within bounds
                if 0 <= grid_y < len(new_grid) and 0 <= grid_x < len(new_grid[0]):
                    new_grid[grid_y][grid_x] = 1
    
    return new_grid


# Example usage
if __name__ == "__main__":
    # Example current grid state (20x10)
    example_grid = [[0 for _ in range(10)] for _ in range(20)]
    
    # Add some existing pieces to the grid
    example_grid[19] = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1]
    example_grid[18] = [1, 0, 1, 1, 0, 1, 1, 1, 0, 1]
    
    # Standard Tetris piece types
    tetromino_types = ['I', 'O', 'T', 'S', 'Z', 'J', 'L']
    
    # Get the most adversarial piece
    adversarial_piece = get_adversarial_piece(example_grid, tetromino_types)
    print(f"Adversarial AI selects piece: {adversarial_piece}")