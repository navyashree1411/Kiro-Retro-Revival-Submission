def calculate_badness_score(grid, rows=20, cols=10):
    """
    Calculate the badness score for a Tetris grid that an Adversarial AI will maximize.
    
    The score is a weighted sum of three features:
    1. Aggregate Height: Sum of the height of every column
    2. Holes: Count of all empty cells that have at least one occupied cell above them
    3. Bumpiness: Sum of the absolute difference in height between adjacent columns
    
    Args:
        grid: 2D list/array representing the Tetris board (rows x cols)
        rows: Number of rows in the grid (default: 20)
        cols: Number of columns in the grid (default: 10)
    
    Returns:
        int: The badness score (higher is worse for the player)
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
    # Higher weights make the AI prioritize creating these "bad" conditions
    aggregate_height_weight = 0.5
    holes_weight = 0.35
    bumpiness_weight = 0.18
    
    badness_score = (
        aggregate_height_weight * aggregate_height +
        holes_weight * holes +
        bumpiness_weight * bumpiness
    )
    
    return int(badness_score)


# Example usage and test cases
if __name__ == "__main__":
    # Test case 1: Empty grid
    empty_grid = [[0 for _ in range(10)] for _ in range(20)]
    print(f"Empty grid score: {calculate_badness_score(empty_grid)}")
    
    # Test case 2: Grid with some pieces
    test_grid = [[0 for _ in range(10)] for _ in range(20)]
    
    # Add some pieces to create height, holes, and bumpiness
    # Bottom row partially filled
    test_grid[19] = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1]
    # Second row with gaps (creates holes)
    test_grid[18] = [1, 0, 1, 1, 0, 1, 1, 1, 0, 1]
    # Third row
    test_grid[17] = [0, 1, 1, 0, 1, 1, 1, 0, 1, 1]
    
    print(f"Test grid score: {calculate_badness_score(test_grid)}")
    
    # Test case 3: Flat surface (low bumpiness)
    flat_grid = [[0 for _ in range(10)] for _ in range(20)]
    flat_grid[19] = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    flat_grid[18] = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    print(f"Flat grid score: {calculate_badness_score(flat_grid)}")
    
    # Test case 4: Very bumpy surface
    bumpy_grid = [[0 for _ in range(10)] for _ in range(20)]
    # Create alternating heights
    for col in range(10):
        height = 3 if col % 2 == 0 else 1
        for row in range(20 - height, 20):
            bumpy_grid[row][col] = 1
    print(f"Bumpy grid score: {calculate_badness_score(bumpy_grid)}")