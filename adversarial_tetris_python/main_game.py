import pygame
import sys
import time
import copy
from get_adversarial_piece import get_adversarial_piece, get_piece_shape, calculate_badness_score

# Initialize Pygame
pygame.init()

# Constants
GRID_WIDTH = 10
GRID_HEIGHT = 20
CELL_SIZE = 30
WINDOW_WIDTH = GRID_WIDTH * CELL_SIZE + 200  # Extra space for UI
WINDOW_HEIGHT = GRID_HEIGHT * CELL_SIZE + 100

# Colors - Retro Revival Palette
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
GRAY = (128, 128, 128)

# Retro CRT Colors
DARK_GREEN = (0, 100, 0)
BRIGHT_GREEN = (0, 255, 100)
AMBER = (255, 191, 0)
SCANLINE_COLOR = (0, 0, 0, 80)  # Semi-transparent black
GHOST_ALPHA = 60  # Transparency for ghost piece

# Tetris piece colors
PIECE_COLORS = {
    'I': CYAN,
    'O': YELLOW,
    'T': PURPLE,
    'S': GREEN,
    'Z': RED,
    'J': BLUE,
    'L': ORANGE
}

# All shape types for adversarial AI
ALL_SHAPE_TYPES = ['I', 'O', 'T', 'S', 'Z', 'J', 'L']

class TetrisGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("ADVERSARIAL TETRIS - RETRO REVIVAL")
        self.clock = pygame.time.Clock()
        
        # Retro fonts
        self.title_font = pygame.font.Font(None, 48)
        self.ui_font = pygame.font.Font(None, 32)
        self.small_font = pygame.font.Font(None, 24)
        
        # Initialize game grid
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        
        # Current piece state
        self.current_piece_type = None
        self.current_piece_shape = None
        self.current_piece_x = 0
        self.current_piece_y = 0
        self.current_rotation = 0
        
        # Ghost piece position
        self.ghost_y = 0
        
        # Game state
        self.score = 0
        self.lines_cleared = 0
        self.drop_time = 0
        self.drop_speed = 500  # milliseconds
        
        # CRT effect surface
        self.scanline_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        self.create_scanlines()
        
        # Generate first piece using adversarial AI
        self.spawn_new_piece()
    
    def create_scanlines(self):
        """Create CRT scanline effect surface"""
        self.scanline_surface.fill((0, 0, 0, 0))  # Transparent
        
        # Draw horizontal scanlines
        for y in range(0, WINDOW_HEIGHT, 2):
            pygame.draw.line(self.scanline_surface, SCANLINE_COLOR, 
                           (0, y), (WINDOW_WIDTH, y), 1)
    
    def calculate_ghost_position(self):
        """Calculate where the current piece would land if dropped"""
        if not self.current_piece_shape:
            return self.current_piece_y
        
        ghost_y = self.current_piece_y
        
        # Keep moving down until we hit something
        while self.is_valid_position(self.current_piece_x, ghost_y + 1):
            ghost_y += 1
        
        return ghost_y
    
    def spawn_new_piece(self):
        """Spawn a new piece using the adversarial AI selection"""
        # Use adversarial AI to select the worst piece for the player
        self.current_piece_type = get_adversarial_piece(self.grid, ALL_SHAPE_TYPES)
        
        # If AI returns None (shouldn't happen), fallback to first piece
        if self.current_piece_type is None:
            self.current_piece_type = ALL_SHAPE_TYPES[0]
        
        self.current_rotation = 0
        self.current_piece_shape = get_piece_shape(self.current_piece_type, self.current_rotation)
        
        # Start at top center
        self.current_piece_x = GRID_WIDTH // 2 - len(self.current_piece_shape[0]) // 2
        self.current_piece_y = 0
        
        # Update ghost position
        self.ghost_y = self.calculate_ghost_position()
        
        # Check for game over
        if not self.is_valid_position(self.current_piece_x, self.current_piece_y):
            self.game_over()
    
    def is_valid_position(self, x, y, shape=None):
        """Check if the current piece position is valid"""
        if shape is None:
            shape = self.current_piece_shape
        
        for py in range(len(shape)):
            for px in range(len(shape[0])):
                if shape[py][px] == 1:
                    new_x = x + px
                    new_y = y + py
                    
                    # Check bounds
                    if new_x < 0 or new_x >= GRID_WIDTH or new_y >= GRID_HEIGHT:
                        return False
                    
                    # Check collision with existing pieces
                    if new_y >= 0 and self.grid[new_y][new_x] != 0:
                        return False
        
        return True
    
    def place_piece(self):
        """Place the current piece on the grid"""
        for py in range(len(self.current_piece_shape)):
            for px in range(len(self.current_piece_shape[0])):
                if self.current_piece_shape[py][px] == 1:
                    grid_x = self.current_piece_x + px
                    grid_y = self.current_piece_y + py
                    
                    if 0 <= grid_y < GRID_HEIGHT and 0 <= grid_x < GRID_WIDTH:
                        self.grid[grid_y][grid_x] = 1
        
        # Check for line clears
        self.clear_lines()
        
        # Spawn new piece
        self.spawn_new_piece()
    
    def clear_lines(self):
        """Clear completed lines and update score"""
        lines_to_clear = []
        
        # Find completed lines
        for y in range(GRID_HEIGHT):
            if all(self.grid[y][x] != 0 for x in range(GRID_WIDTH)):
                lines_to_clear.append(y)
        
        # Remove completed lines
        for y in sorted(lines_to_clear, reverse=True):
            del self.grid[y]
            self.grid.insert(0, [0 for _ in range(GRID_WIDTH)])
        
        # Update score
        if lines_to_clear:
            self.lines_cleared += len(lines_to_clear)
            self.score += len(lines_to_clear) * 100
    
    def rotate_piece(self):
        """Rotate the current piece"""
        print(f"Rotate piece called - Current rotation: {self.current_rotation}")
        new_rotation = (self.current_rotation + 1) % 4
        new_shape = get_piece_shape(self.current_piece_type, new_rotation)
        
        if self.is_valid_position(self.current_piece_x, self.current_piece_y, new_shape):
            print(f"Rotation successful - New rotation: {new_rotation}")
            self.current_rotation = new_rotation
            self.current_piece_shape = new_shape
            # Update ghost position when piece rotates
            self.ghost_y = self.calculate_ghost_position()
        else:
            print(f"Rotation blocked - Cannot rotate to position {new_rotation}")
    
    def move_piece(self, dx, dy):
        """Move the current piece"""
        new_x = self.current_piece_x + dx
        new_y = self.current_piece_y + dy
        
        if self.is_valid_position(new_x, new_y):
            self.current_piece_x = new_x
            self.current_piece_y = new_y
            # Update ghost position when piece moves
            self.ghost_y = self.calculate_ghost_position()
            return True
        return False
    
    def drop_piece(self):
        """Drop the piece one row down"""
        if not self.move_piece(0, 1):
            self.place_piece()
    
    def hard_drop(self):
        """Drop piece to the bottom immediately"""
        while self.move_piece(0, 1):
            pass
        self.place_piece()
    
    def draw_grid(self):
        """Draw the game grid with retro styling"""
        # Draw grid lines with retro green color
        for x in range(GRID_WIDTH + 1):
            pygame.draw.line(self.screen, DARK_GREEN, 
                           (x * CELL_SIZE, 0), 
                           (x * CELL_SIZE, GRID_HEIGHT * CELL_SIZE))
        
        for y in range(GRID_HEIGHT + 1):
            pygame.draw.line(self.screen, DARK_GREEN, 
                           (0, y * CELL_SIZE), 
                           (GRID_WIDTH * CELL_SIZE, y * CELL_SIZE))
        
        # Draw placed pieces with retro glow effect
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                if self.grid[y][x] != 0:
                    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                    # Main block
                    pygame.draw.rect(self.screen, BRIGHT_GREEN, rect)
                    # Inner glow
                    inner_rect = pygame.Rect(x * CELL_SIZE + 2, y * CELL_SIZE + 2, 
                                           CELL_SIZE - 4, CELL_SIZE - 4)
                    pygame.draw.rect(self.screen, WHITE, inner_rect)
                    # Border
                    pygame.draw.rect(self.screen, DARK_GREEN, rect, 2)
    
    def draw_ghost_piece(self):
        """Draw the ghost piece showing where the current piece will land"""
        if self.current_piece_shape and self.ghost_y != self.current_piece_y:
            # Create a semi-transparent surface for the ghost piece
            ghost_surface = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
            ghost_color = (*GRAY, GHOST_ALPHA)  # Semi-transparent gray
            
            for py in range(len(self.current_piece_shape)):
                for px in range(len(self.current_piece_shape[0])):
                    if self.current_piece_shape[py][px] == 1:
                        x = (self.current_piece_x + px) * CELL_SIZE
                        y = (self.ghost_y + py) * CELL_SIZE
                        
                        # Draw ghost block with transparency
                        ghost_surface.fill((0, 0, 0, 0))  # Clear surface
                        pygame.draw.rect(ghost_surface, ghost_color, 
                                       (0, 0, CELL_SIZE, CELL_SIZE))
                        pygame.draw.rect(ghost_surface, (*WHITE, GHOST_ALPHA), 
                                       (2, 2, CELL_SIZE - 4, CELL_SIZE - 4))
                        pygame.draw.rect(ghost_surface, (*GRAY, GHOST_ALPHA), 
                                       (0, 0, CELL_SIZE, CELL_SIZE), 2)
                        
                        self.screen.blit(ghost_surface, (x, y))
    
    def draw_current_piece(self):
        """Draw the currently falling piece with enhanced retro styling"""
        if self.current_piece_shape:
            color = PIECE_COLORS.get(self.current_piece_type, WHITE)
            
            for py in range(len(self.current_piece_shape)):
                for px in range(len(self.current_piece_shape[0])):
                    if self.current_piece_shape[py][px] == 1:
                        x = (self.current_piece_x + px) * CELL_SIZE
                        y = (self.current_piece_y + py) * CELL_SIZE
                        
                        rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                        # Main piece with glow effect
                        pygame.draw.rect(self.screen, color, rect)
                        # Inner highlight
                        inner_rect = pygame.Rect(x + 3, y + 3, CELL_SIZE - 6, CELL_SIZE - 6)
                        pygame.draw.rect(self.screen, WHITE, inner_rect)
                        # Border
                        pygame.draw.rect(self.screen, BLACK, rect, 2)
    
    def draw_ui(self):
        """Draw enhanced retro UI information"""
        ui_x = GRID_WIDTH * CELL_SIZE + 15
        
        # Title
        title_text = self.title_font.render("ADVERSARIAL", True, AMBER)
        self.screen.blit(title_text, (ui_x, 10))
        title_text2 = self.title_font.render("TETRIS AI", True, AMBER)
        self.screen.blit(title_text2, (ui_x, 50))
        
        # Separator line
        pygame.draw.line(self.screen, BRIGHT_GREEN, 
                        (ui_x, 90), (ui_x + 150, 90), 2)
        
        # Score with retro styling
        score_label = self.small_font.render("SCORE", True, BRIGHT_GREEN)
        self.screen.blit(score_label, (ui_x, 110))
        score_text = self.ui_font.render(f"{self.score:06d}", True, WHITE)
        self.screen.blit(score_text, (ui_x, 130))
        
        # Lines cleared
        lines_label = self.small_font.render("LINES", True, BRIGHT_GREEN)
        self.screen.blit(lines_label, (ui_x, 170))
        lines_text = self.ui_font.render(f"{self.lines_cleared:03d}", True, WHITE)
        self.screen.blit(lines_text, (ui_x, 190))
        
        # Current piece type
        piece_label = self.small_font.render("AI SELECTED", True, BRIGHT_GREEN)
        self.screen.blit(piece_label, (ui_x, 230))
        piece_text = self.ui_font.render(f"PIECE: {self.current_piece_type}", True, AMBER)
        self.screen.blit(piece_text, (ui_x, 250))
        
        # Prominent Badness Score Display
        pygame.draw.rect(self.screen, RED, (ui_x - 5, 285, 160, 60), 2)
        badness_label = self.small_font.render("BADNESS SCORE", True, RED)
        self.screen.blit(badness_label, (ui_x, 290))
        
        badness = calculate_badness_score(self.grid)
        badness_text = self.title_font.render(f"{badness}", True, RED)
        self.screen.blit(badness_text, (ui_x + 20, 310))
        
        # Separator line
        pygame.draw.line(self.screen, BRIGHT_GREEN, 
                        (ui_x, 360), (ui_x + 150, 360), 2)
        
        # Instructions with retro styling
        instructions = [
            ("CONTROLS", BRIGHT_GREEN),
            ("← → - MOVE", WHITE),
            ("↑ - ROTATE", WHITE),
            ("↓ - SOFT DROP", WHITE),
            ("SPACE - HARD DROP", WHITE),
            ("ESC - QUIT", WHITE)
        ]
        
        for i, (instruction, color) in enumerate(instructions):
            font = self.small_font if i == 0 else pygame.font.Font(None, 20)
            text = font.render(instruction, True, color)
            self.screen.blit(text, (ui_x, 380 + i * 22))
        
        # Ghost piece indicator
        ghost_label = self.small_font.render("GHOST PIECE: ON", True, GRAY)
        self.screen.blit(ghost_label, (ui_x, 520))
    
    def game_over(self):
        """Handle game over"""
        print(f"Game Over! Final Score: {self.score}, Lines Cleared: {self.lines_cleared}")
        pygame.quit()
        sys.exit()
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_LEFT:  # Move left
                    print("Left arrow pressed - moving left")
                    self.move_piece(-1, 0)
                elif event.key == pygame.K_RIGHT:  # Move right
                    print("Right arrow pressed - moving right")
                    self.move_piece(1, 0)
                elif event.key == pygame.K_DOWN:  # Soft drop
                    print("Down arrow pressed - soft drop")
                    self.drop_piece()
                elif event.key == pygame.K_UP:  # Rotate
                    print("Up arrow pressed - rotating piece")
                    self.rotate_piece()
                elif event.key == pygame.K_SPACE:  # Hard drop
                    print("Space pressed - hard drop")
                    self.hard_drop()
    
    def update(self):
        """Update game state"""
        current_time = pygame.time.get_ticks()
        
        # Auto drop
        if current_time - self.drop_time > self.drop_speed:
            self.drop_piece()
            self.drop_time = current_time
    
    def draw(self):
        """Draw everything with retro CRT effects"""
        self.screen.fill(BLACK)
        
        # Draw game elements
        self.draw_grid()
        self.draw_ghost_piece()  # Draw ghost piece before current piece
        self.draw_current_piece()
        self.draw_ui()
        
        # Apply CRT scanline effect over everything
        self.screen.blit(self.scanline_surface, (0, 0))
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        self.drop_time = pygame.time.get_ticks()
        
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)  # 60 FPS


if __name__ == "__main__":
    print("=" * 50)
    print("ADVERSARIAL TETRIS - RETRO REVIVAL")
    print("=" * 50)
    print("The AI will select pieces to maximize your difficulty!")
    print("Features:")
    print("• Ghost Piece - Shows where your piece will land")
    print("• CRT Scanlines - Authentic retro visual effect")
    print("• Real-time Badness Score - See how evil the AI is!")
    print("=" * 50)
    print("Controls: Arrow Keys=Move/Rotate, Space=Hard Drop, ESC=Quit")
    print("=" * 50)
    
    game = TetrisGame()
    game.run()