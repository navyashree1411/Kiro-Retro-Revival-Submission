/**
 * Classic Snake Game - Retro Gaming Platform
 * Complete implementation with collision detection, scoring, and game state management
 */

class SnakeGame {
    constructor() {
        this.canvas = null;
        this.ctx = null;
        this.gameState = {
            isRunning: false,
            isPaused: false,
            score: 0,
            highScore: this.loadHighScore(),
            gameSpeed: 150 // milliseconds between moves
        };
        
        this.board = {
            width: 400,
            height: 400,
            cellSize: 20
        };
        
        this.snake = {
            body: [],
            direction: { x: 1, y: 0 },
            nextDirection: { x: 1, y: 0 }
        };
        
        this.food = {
            position: { x: 0, y: 0 },
            value: 10
        };
        
        this.lastMoveTime = 0;
        this.animationId = null;
        this.inputBuffer = [];
        this.maxInputBuffer = 2;
        
        this.init();
    }

    /**
     * Initialize the game
     */
    init() {
        this.canvas = document.getElementById('gameCanvas');
        if (!this.canvas) {
            console.error('Game canvas not found');
            return;
        }
        
        this.ctx = this.canvas.getContext('2d');
        this.setupEventListeners();
        this.updateUI();
        this.resetGame();
        
        // Ensure canvas is ready for input
        this.canvas.focus();
        
        console.log('Snake game initialized - Ready for input');
    }

    /**
     * Set up event listeners for input handling
     */
    setupEventListeners() {
        // Single keyboard input handler with proper event handling
        document.addEventListener('keydown', (event) => {
            this.handleKeyPress(event);
        }, { passive: false });
        
        // Focus canvas for better input handling
        this.canvas.addEventListener('click', () => {
            this.canvas.focus();
        });
        
        this.canvas.setAttribute('tabindex', '0');
        
        // Ensure canvas is focused initially
        setTimeout(() => {
            this.canvas.focus();
        }, 100);
    }

    /**
     * Handle keyboard input with proper game state management
     * @param {KeyboardEvent} event - Keyboard event
     */
    handleKeyPress(event) {
        const key = event.code || event.key;
        
        // Always prevent default for game keys to avoid page scrolling
        if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(key)) {
            event.preventDefault();
        }
        
        // Handle directional input - start game automatically if not running
        switch (key) {
            case 'ArrowUp':
            case 'KeyW':
                if (!this.gameState.isRunning) {
                    this.startGame();
                }
                if (this.gameState.isRunning && !this.gameState.isPaused) {
                    this.addDirectionToBuffer({ x: 0, y: -1 });
                }
                break;
            case 'ArrowDown':
            case 'KeyS':
                if (!this.gameState.isRunning) {
                    this.startGame();
                }
                if (this.gameState.isRunning && !this.gameState.isPaused) {
                    this.addDirectionToBuffer({ x: 0, y: 1 });
                }
                break;
            case 'ArrowLeft':
            case 'KeyA':
                if (!this.gameState.isRunning) {
                    this.startGame();
                }
                if (this.gameState.isRunning && !this.gameState.isPaused) {
                    this.addDirectionToBuffer({ x: -1, y: 0 });
                }
                break;
            case 'ArrowRight':
            case 'KeyD':
                if (!this.gameState.isRunning) {
                    this.startGame();
                }
                if (this.gameState.isRunning && !this.gameState.isPaused) {
                    this.addDirectionToBuffer({ x: 1, y: 0 });
                }
                break;
            case 'Space':
                if (this.gameState.isRunning) {
                    this.togglePause();
                } else {
                    this.startGame();
                }
                break;
            case 'KeyR':
            case 'r':
                event.preventDefault();
                this.restartGame();
                break;
        }
        
        // Debug logging
        console.log(`Key pressed: ${key}, Game running: ${this.gameState.isRunning}, Paused: ${this.gameState.isPaused}`);
    }

    /**
     * Add direction change to input buffer to prevent invalid moves
     * @param {Object} direction - New direction {x, y}
     */
    addDirectionToBuffer(direction) {
        // Prevent opposite direction (can't go backwards into self)
        const currentDir = this.snake.direction;
        if (direction.x === -currentDir.x && direction.y === -currentDir.y) {
            console.log('Blocked opposite direction');
            return;
        }
        
        // Clear buffer and add new direction for immediate response
        this.inputBuffer = [direction];
        
        console.log(`Direction added to buffer: ${direction.x}, ${direction.y}`);
    }

    /**
     * Process input buffer and update snake direction
     */
    processInputBuffer() {
        if (this.inputBuffer.length > 0) {
            const nextDirection = this.inputBuffer.shift();
            
            // Double-check direction is valid
            const currentDir = this.snake.direction;
            if (nextDirection.x !== -currentDir.x || nextDirection.y !== -currentDir.y) {
                this.snake.direction = nextDirection;
            }
        }
    }

    /**
     * Start the game
     */
    startGame() {
        if (this.gameState.isRunning) return;
        
        this.gameState.isRunning = true;
        this.gameState.isPaused = false;
        this.lastMoveTime = performance.now();
        this.inputBuffer = []; // Clear any buffered input
        this.updateUI();
        this.hideGameOver(); // Hide game over modal if visible
        this.gameLoop();
        
        console.log('Game started - Snake should now respond to arrow keys');
    }

    /**
     * Toggle pause state
     */
    togglePause() {
        if (!this.gameState.isRunning) return;
        
        this.gameState.isPaused = !this.gameState.isPaused;
        
        if (!this.gameState.isPaused) {
            this.lastMoveTime = performance.now();
            this.gameLoop();
        }
        
        this.updateUI();
        console.log(`Game ${this.gameState.isPaused ? 'paused' : 'resumed'}`);
    }

    /**
     * Restart the game
     */
    restartGame() {
        this.gameState.isRunning = false;
        this.gameState.isPaused = false;
        this.gameState.score = 0;
        
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
            this.animationId = null;
        }
        
        this.resetGame();
        this.updateUI();
        this.hideGameOver();
        
        console.log('Game restarted');
    }

    /**
     * Reset game to initial state
     */
    resetGame() {
        // Initialize snake in center, moving right
        const centerX = Math.floor(this.board.width / this.board.cellSize / 2);
        const centerY = Math.floor(this.board.height / this.board.cellSize / 2);
        
        this.snake.body = [
            { x: centerX, y: centerY },
            { x: centerX - 1, y: centerY },
            { x: centerX - 2, y: centerY }
        ];
        
        this.snake.direction = { x: 1, y: 0 };
        this.snake.nextDirection = { x: 1, y: 0 };
        this.inputBuffer = [];
        
        this.generateFood();
        this.render();
    }

    /**
     * Generate food at random location
     */
    generateFood() {
        const maxX = Math.floor(this.board.width / this.board.cellSize);
        const maxY = Math.floor(this.board.height / this.board.cellSize);
        
        let attempts = 0;
        const maxAttempts = 100;
        
        do {
            this.food.position = {
                x: Math.floor(Math.random() * maxX),
                y: Math.floor(Math.random() * maxY)
            };
            attempts++;
        } while (this.isPositionOnSnake(this.food.position) && attempts < maxAttempts);
        
        // If we can't find a free spot, game is essentially won
        if (attempts >= maxAttempts) {
            console.log('Board full - player wins!');
            this.endGame();
        }
    }

    /**
     * Check if position is occupied by snake
     * @param {Object} position - Position to check {x, y}
     * @returns {boolean} True if position is on snake
     */
    isPositionOnSnake(position) {
        return this.snake.body.some(segment => 
            segment.x === position.x && segment.y === position.y
        );
    }

    /**
     * Main game loop
     * @param {number} currentTime - Current timestamp
     */
    gameLoop(currentTime = performance.now()) {
        if (!this.gameState.isRunning || this.gameState.isPaused) {
            return;
        }
        
        // Always process input buffer for responsiveness
        this.processInputBuffer();
        
        // Check if enough time has passed for next move
        if (currentTime - this.lastMoveTime >= this.gameState.gameSpeed) {
            this.updateGame();
            this.lastMoveTime = currentTime;
        }
        
        this.render();
        
        if (this.gameState.isRunning) {
            this.animationId = requestAnimationFrame((time) => this.gameLoop(time));
        }
    }

    /**
     * Update game state (move snake, check collisions, etc.)
     */
    updateGame() {
        // Move snake
        const head = { ...this.snake.body[0] };
        head.x += this.snake.direction.x;
        head.y += this.snake.direction.y;
        
        // Check wall collision
        const maxX = Math.floor(this.board.width / this.board.cellSize);
        const maxY = Math.floor(this.board.height / this.board.cellSize);
        
        if (head.x < 0 || head.x >= maxX || head.y < 0 || head.y >= maxY) {
            this.endGame();
            return;
        }
        
        // Check self collision
        if (this.isPositionOnSnake(head)) {
            this.endGame();
            return;
        }
        
        // Add new head
        this.snake.body.unshift(head);
        
        // Check food collision
        if (head.x === this.food.position.x && head.y === this.food.position.y) {
            this.eatFood();
        } else {
            // Remove tail if no food eaten
            this.snake.body.pop();
        }
    }

    /**
     * Handle food consumption
     */
    eatFood() {
        this.gameState.score += this.food.value;
        
        // Increase speed slightly as score increases
        if (this.gameState.score % 50 === 0 && this.gameState.gameSpeed > 80) {
            this.gameState.gameSpeed -= 5;
        }
        
        this.generateFood();
        this.updateUI();
        
        console.log(`Food eaten! Score: ${this.gameState.score}`);
    }

    /**
     * End the game
     */
    endGame() {
        this.gameState.isRunning = false;
        
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
            this.animationId = null;
        }
        
        // Check for high score
        if (this.gameState.score > this.gameState.highScore) {
            this.gameState.highScore = this.gameState.score;
            this.saveHighScore();
        }
        
        this.updateUI();
        this.showGameOver();
        
        console.log(`Game ended. Final score: ${this.gameState.score}`);
    }

    /**
     * Render the game
     */
    render() {
        // Clear canvas
        this.ctx.fillStyle = '#000000';
        this.ctx.fillRect(0, 0, this.board.width, this.board.height);
        
        // Draw grid (subtle)
        this.drawGrid();
        
        // Draw food
        this.drawFood();
        
        // Draw snake
        this.drawSnake();
        
        // Draw pause overlay if paused
        if (this.gameState.isPaused) {
            this.drawPauseOverlay();
        }
    }

    /**
     * Draw subtle grid lines
     */
    drawGrid() {
        this.ctx.strokeStyle = 'rgba(0, 255, 65, 0.1)';
        this.ctx.lineWidth = 1;
        
        // Vertical lines
        for (let x = 0; x <= this.board.width; x += this.board.cellSize) {
            this.ctx.beginPath();
            this.ctx.moveTo(x, 0);
            this.ctx.lineTo(x, this.board.height);
            this.ctx.stroke();
        }
        
        // Horizontal lines
        for (let y = 0; y <= this.board.height; y += this.board.cellSize) {
            this.ctx.beginPath();
            this.ctx.moveTo(0, y);
            this.ctx.lineTo(this.board.width, y);
            this.ctx.stroke();
        }
    }

    /**
     * Draw the snake
     */
    drawSnake() {
        this.snake.body.forEach((segment, index) => {
            const x = segment.x * this.board.cellSize;
            const y = segment.y * this.board.cellSize;
            
            if (index === 0) {
                // Draw head
                this.ctx.fillStyle = '#00ffff';
                this.ctx.fillRect(x + 1, y + 1, this.board.cellSize - 2, this.board.cellSize - 2);
                
                // Add glow effect
                this.ctx.shadowColor = '#00ffff';
                this.ctx.shadowBlur = 10;
                this.ctx.fillRect(x + 1, y + 1, this.board.cellSize - 2, this.board.cellSize - 2);
                this.ctx.shadowBlur = 0;
            } else {
                // Draw body
                this.ctx.fillStyle = '#00ff41';
                this.ctx.fillRect(x + 1, y + 1, this.board.cellSize - 2, this.board.cellSize - 2);
            }
        });
    }

    /**
     * Draw the food
     */
    drawFood() {
        const x = this.food.position.x * this.board.cellSize;
        const y = this.food.position.y * this.board.cellSize;
        
        // Pulsing food effect
        const pulse = Math.sin(Date.now() * 0.01) * 0.2 + 0.8;
        const size = this.board.cellSize * pulse;
        const offset = (this.board.cellSize - size) / 2;
        
        this.ctx.fillStyle = '#ffb000';
        this.ctx.fillRect(x + offset, y + offset, size, size);
        
        // Add glow
        this.ctx.shadowColor = '#ffb000';
        this.ctx.shadowBlur = 15;
        this.ctx.fillRect(x + offset, y + offset, size, size);
        this.ctx.shadowBlur = 0;
    }

    /**
     * Draw pause overlay
     */
    drawPauseOverlay() {
        this.ctx.fillStyle = 'rgba(0, 0, 0, 0.7)';
        this.ctx.fillRect(0, 0, this.board.width, this.board.height);
        
        this.ctx.fillStyle = '#00ffff';
        this.ctx.font = '24px Orbitron, monospace';
        this.ctx.textAlign = 'center';
        this.ctx.fillText('PAUSED', this.board.width / 2, this.board.height / 2);
        
        this.ctx.font = '14px Share Tech Mono, monospace';
        this.ctx.fillText('Press SPACE to resume', this.board.width / 2, this.board.height / 2 + 30);
    }

    /**
     * Update UI elements
     */
    updateUI() {
        // Update score displays
        document.getElementById('scoreValue').textContent = this.gameState.score;
        document.getElementById('highScoreValue').textContent = this.gameState.highScore;
        
        // Update buttons
        const startBtn = document.getElementById('startButton');
        const pauseBtn = document.getElementById('pauseButton');
        const restartBtn = document.getElementById('restartButton');
        
        if (startBtn && pauseBtn && restartBtn) {
            startBtn.disabled = this.gameState.isRunning;
            pauseBtn.disabled = !this.gameState.isRunning;
            restartBtn.disabled = false;
            
            pauseBtn.textContent = this.gameState.isPaused ? 'Resume' : 'Pause';
        }
        
        // Update status message
        const statusElement = document.getElementById('gameStatus');
        if (statusElement) {
            if (!this.gameState.isRunning) {
                statusElement.innerHTML = '<p>Press any arrow key to start! Use arrow keys to move and eat food to grow.</p>';
            } else if (this.gameState.isPaused) {
                statusElement.innerHTML = '<p>Game Paused - Press SPACE to resume</p>';
            } else {
                statusElement.innerHTML = '<p>Game Running - Use arrow keys to control the snake</p>';
            }
        }
    }

    /**
     * Show game over modal
     */
    showGameOver() {
        const modal = document.getElementById('gameOverModal');
        const finalScore = document.getElementById('finalScore');
        const highScoreMessage = document.getElementById('highScoreMessage');
        
        if (modal && finalScore && highScoreMessage) {
            finalScore.textContent = this.gameState.score;
            
            if (this.gameState.score === this.gameState.highScore && this.gameState.score > 0) {
                highScoreMessage.textContent = 'New High Score!';
                highScoreMessage.style.color = 'var(--crt-cyan)';
            } else {
                highScoreMessage.textContent = `High Score: ${this.gameState.highScore}`;
                highScoreMessage.style.color = 'var(--crt-amber)';
            }
            
            modal.style.display = 'block';
        }
    }

    /**
     * Hide game over modal
     */
    hideGameOver() {
        const modal = document.getElementById('gameOverModal');
        if (modal) {
            modal.style.display = 'none';
        }
    }

    /**
     * Load high score from localStorage
     * @returns {number} High score
     */
    loadHighScore() {
        try {
            return parseInt(localStorage.getItem('snakeHighScore') || '0');
        } catch (error) {
            console.warn('Could not load high score:', error);
            return 0;
        }
    }

    /**
     * Save high score to localStorage
     */
    saveHighScore() {
        try {
            localStorage.setItem('snakeHighScore', this.gameState.highScore.toString());
        } catch (error) {
            console.warn('Could not save high score:', error);
        }
    }
}

// Initialize game when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.snakeGame = new SnakeGame();
});

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = SnakeGame;
}