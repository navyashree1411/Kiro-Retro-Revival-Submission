

🎮 Kiro Week 4 Challenge: Retro Revival Submission
Project Name: Retro Arcade Hub & Adversarial Tetris AI
This repository contains the two distinct but complementary projects created for the Kiro Week 4 Challenge: Retro Revival.

The submission is organized into two folders to demonstrate both the Complex Logic (Adversarial AI) and the Retro Aesthetic (Web Hub).

1. 💻 Retro Arcade Hub (The Aesthetic Showcase)
This is a modern, web-based dashboard utilizing HTML, CSS, and JavaScript. It serves as the visual front-end for the entire project, delivering the required "Retro Revival" aesthetic.

Key Features:
Retro Aesthetic: Achieved using styles.css with CRT scanline effects, high-contrast colors, glow effects, and pixel fonts (Orbitron).

Game Integration: Hosts two games: a fully playable Classic Snake and a placeholder link to the Adversarial Tetris engine.

Accessibility: Includes keyboard navigation and responsive design.

How to Run the Web Hub:
Navigate into the retro_arcade_hub_web folder.

Open index.html in any modern web browser.

Click the "Classic Snake" tile to play the functional game.

Click the "Adversarial Tetris" tile to see the placeholder page.

Relevant Files (Aesthetics):
retro_arcade_hub_web/index.html (Main dashboard structure)

retro_arcade_hub_web/styles.css (Contains all CRT and retro styling)

retro_arcade_hub_web/snake.js (Fully functional web game)

2. 🧠 Adversarial Tetris (The Complex Logic Engine)
This project contains the Python/Pygame code that drives the Complex Logic requirement for the challenge. While the web hub only links to this, the Python code demonstrates the core AI complexity.

Key Features:
Adversarial AI: The game logic attempts to select the worst possible next piece for the player.

Heuristic Search: Uses a custom "badness score" to evaluate the board state. The score is based on:

Maximum Column Height

Number of Holes/Gaps

Column Bumpiness (Variance)

Pygame Implementation: Full, playable Tetris environment built using Python and Pygame.

How to Run the Pygame Engine:
Ensure you have Python and the Pygame library installed (pip install pygame).

Open your terminal or command prompt.

Navigate into the adversarial_tetris_python folder.

Execute the main game script:

Bash

python main_game.py
Relevant Files (Complex Logic):
adversarial_tetris_python/main_game.py (Main game loop and Pygame integration)

adversarial_tetris_python/get_adversarial_piece.py (Contains the core AI logic and search algorithm)

Created with the assistance of the Kiro AI Tool.
