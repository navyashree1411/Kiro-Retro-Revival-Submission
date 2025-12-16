/**
 * Retro Gaming Platform - Dashboard Controller
 * Manages game navigation and dashboard functionality
 */

class RetroGamesDashboard {
    constructor() {
        this.games = [
            {
                id: 'snake',
                title: 'Classic Snake',
                description: 'Navigate the snake to eat food and grow longer. Avoid walls and your own tail!',
                url: 'snake.html',
                isActive: true
            },
            {
                id: 'tetris',
                title: 'Adversarial Tetris',
                description: 'Coming soon! A challenging twist on the classic block-stacking game.',
                url: 'tetris.html',
                isActive: true
            }
        ];
        
        this.init();
    }

    /**
     * Initialize the dashboard
     */
    init() {
        this.renderGameTiles();
        this.attachEventListeners();
        this.addKeyboardNavigation();
        console.log('Retro Gaming Platform initialized');
    }

    /**
     * Render game tiles in the grid
     */
    renderGameTiles() {
        const gameGrid = document.getElementById('gameGrid');
        if (!gameGrid) {
            console.error('Game grid container not found');
            return;
        }

        gameGrid.innerHTML = '';

        this.games.forEach((game) => {
            const tile = this.createGameTile(game);
            gameGrid.appendChild(tile);
        });
    }

    /**
     * Create a game tile element
     * @param {Object} game - Game configuration object
     * @returns {HTMLElement} Game tile element
     */
    createGameTile(game) {
        const tile = document.createElement('div');
        tile.className = 'game-tile';
        tile.setAttribute('data-game-id', game.id);
        tile.setAttribute('data-game-url', game.url);
        tile.setAttribute('tabindex', '0');
        tile.setAttribute('role', 'button');
        tile.setAttribute('aria-label', `Launch ${game.title}`);

        // Add visual indicator - Tetris shows "Coming Soon" but is still clickable
        const statusClass = 'active'; // All games are now active/clickable
        tile.classList.add(statusClass);

        // Show "Coming Soon" badge for Tetris as visual indicator only
        const comingSoonBadge = game.id === 'tetris' ? '<span class="coming-soon">Coming Soon</span>' : '';

        tile.innerHTML = `
            <h3>${game.title}</h3>
            <p>${game.description}</p>
            ${comingSoonBadge}
        `;

        return tile;
    }

    /**
     * Attach event listeners to game tiles
     */
    attachEventListeners() {
        const gameGrid = document.getElementById('gameGrid');
        
        gameGrid.addEventListener('click', (event) => {
            const tile = event.target.closest('.game-tile');
            if (tile) {
                this.handleGameTileClick(tile);
            }
        });

        // Keyboard support for accessibility
        gameGrid.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
                const tile = event.target.closest('.game-tile');
                if (tile) {
                    event.preventDefault();
                    this.handleGameTileClick(tile);
                }
            }
        });
    }

    /**
     * Handle game tile click/activation
     * @param {HTMLElement} tile - The clicked game tile
     */
    handleGameTileClick(tile) {
        const gameId = tile.getAttribute('data-game-id');
        const gameUrl = tile.getAttribute('data-game-url');
        const game = this.games.find(g => g.id === gameId);

        if (!game) {
            console.error(`Game not found: ${gameId}`);
            return;
        }

        // Always launch the game - no navigation blocking
        this.launchGame(gameUrl, game.title);
    }

    /**
     * Launch a game in a new tab
     * @param {string} url - Game URL
     * @param {string} title - Game title for logging
     */
    launchGame(url, title) {
        try {
            // Add visual feedback
            this.addLaunchFeedback();
            
            // Open game in new tab
            const gameWindow = window.open(url, '_blank', 'noopener,noreferrer');
            
            if (!gameWindow) {
                // Handle popup blocker
                this.showPopupBlockedMessage(url, title);
            } else {
                console.log(`Launched ${title} at ${url}`);
            }
        } catch (error) {
            console.error(`Failed to launch ${title}:`, error);
            this.showErrorMessage(`Failed to launch ${title}. Please try again.`);
        }
    }

    /**
     * Add visual feedback when launching a game
     */
    addLaunchFeedback() {
        const body = document.body;
        body.style.filter = 'brightness(1.2)';
        setTimeout(() => {
            body.style.filter = '';
        }, 200);
    }



    /**
     * Show popup blocked message with alternative
     * @param {string} url - Game URL
     * @param {string} title - Game title
     */
    showPopupBlockedMessage(url, title) {
        const message = `
            Popup blocked! Please allow popups for this site, or 
            <a href="${url}" target="_blank" style="color: var(--crt-cyan); text-decoration: underline;">
                click here to open ${title}
            </a>
        `;
        this.showMessage('Popup Blocked', message, 'warning');
    }

    /**
     * Show error message
     * @param {string} message - Error message
     */
    showErrorMessage(message) {
        this.showMessage('Error', message, 'error');
    }

    /**
     * Show a modal message
     * @param {string} title - Message title
     * @param {string} content - Message content
     * @param {string} type - Message type (info, warning, error)
     */
    showMessage(title, content, type = 'info') {
        // Remove existing message if any
        const existing = document.querySelector('.message-modal');
        if (existing) {
            existing.remove();
        }

        const modal = document.createElement('div');
        modal.className = `message-modal ${type}`;
        modal.innerHTML = `
            <div class="message-content">
                <h3>${title}</h3>
                <p>${content}</p>
                <button class="btn" onclick="this.closest('.message-modal').remove()">
                    OK
                </button>
            </div>
        `;

        // Add modal styles
        modal.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.8);
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1001;
        `;

        const content_div = modal.querySelector('.message-content');
        content_div.style.cssText = `
            background: var(--crt-bg);
            border: 2px solid var(--crt-green);
            border-radius: 8px;
            padding: var(--spacing-lg);
            text-align: center;
            max-width: 400px;
            margin: var(--spacing-md);
        `;

        document.body.appendChild(modal);

        // Auto-remove after 5 seconds for info messages
        if (type === 'info') {
            setTimeout(() => {
                if (modal.parentNode) {
                    modal.remove();
                }
            }, 5000);
        }
    }

    /**
     * Add keyboard navigation support
     */
    addKeyboardNavigation() {
        document.addEventListener('keydown', (event) => {
            const tiles = Array.from(document.querySelectorAll('.game-tile'));
            const currentIndex = tiles.findIndex(tile => tile === document.activeElement);

            switch (event.key) {
                case 'ArrowRight':
                case 'ArrowDown':
                    event.preventDefault();
                    const nextIndex = (currentIndex + 1) % tiles.length;
                    tiles[nextIndex].focus();
                    break;
                
                case 'ArrowLeft':
                case 'ArrowUp':
                    event.preventDefault();
                    const prevIndex = currentIndex <= 0 ? tiles.length - 1 : currentIndex - 1;
                    tiles[prevIndex].focus();
                    break;
                
                case 'Home':
                    event.preventDefault();
                    tiles[0].focus();
                    break;
                
                case 'End':
                    event.preventDefault();
                    tiles[tiles.length - 1].focus();
                    break;
            }
        });
    }

    /**
     * Get game configuration by ID
     * @param {string} gameId - Game identifier
     * @returns {Object|null} Game configuration or null if not found
     */
    getGame(gameId) {
        return this.games.find(game => game.id === gameId) || null;
    }

    /**
     * Add a new game to the dashboard
     * @param {Object} gameConfig - Game configuration
     */
    addGame(gameConfig) {
        this.games.push(gameConfig);
        this.renderGameTiles();
    }

    /**
     * Update game status
     * @param {string} gameId - Game identifier
     * @param {boolean} isActive - Active status
     */
    updateGameStatus(gameId, isActive) {
        const game = this.getGame(gameId);
        if (game) {
            game.isActive = isActive;
            this.renderGameTiles();
        }
    }
}

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.retroDashboard = new RetroGamesDashboard();
});

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = RetroGamesDashboard;
}