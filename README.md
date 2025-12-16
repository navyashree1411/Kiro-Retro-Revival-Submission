🕹️ Kiro Week 4 Challenge Submission: Retro Arcade Hub
Project Name: Retro Arcade Hub & Adversarial Tetris AI
This repository showcases a complete two-part project, demonstrating both Complex Logic and a strong Retro Revival Aesthetic for the Kiro Week 4 Challenge.

1. 🧠 Complex Logic Engine: Adversarial Tetris (Python/Pygame)
This project contains the Python code that satisfies the Complex Logic requirement by implementing an intentionally difficult AI opponent.

Core Feature: Adversarial AI
The game logic attempts to select the worst possible next piece for the player.

Heuristic Search: Uses a custom "badness score" to evaluate the board state.

Badness Metrics: The score is calculated based on:

Maximum Column Height

Number of Holes/Gaps

Column Bumpiness (Variance)

How to Run the Pygame Engine:
Dependencies: Install Python and Pygame (pip install pygame).

Navigate: Go to the adversarial_tetris_python folder.

Execute: Run the script in your terminal: python main_game.py

Relevant Files:
adversarial_tetris_python/get_adversarial_piece.py (Core AI logic)

2. 💻 Retro Aesthetic: The Arcade Hub (HTML/CSS/JS)
This is the visual front-end dashboard, delivering the Retro Revival Aesthetic and a polished user experience.

Aesthetic & UX Features:
📺 CRT Aesthetic: Achieved using advanced CSS (styles.css) for scanline overlays, high-contrast glow effects, and pixel fonts.

🐍 Functional Game: Includes a fully playable Classic Snake game built in JavaScript.

🔗 Navigation: Clean dashboard with links to both the Snake game and the Tetris engine placeholder.

How to Launch the Web Hub:
Navigate: Go to the retro_arcade_hub_web folder.

Launch: Open index.html in any web browser.

Relevant Files:
retro_arcade_hub_web/index.html (Main dashboard)

retro_arcade_hub_web/styles.css (The aesthetic engine)

This project was developed with the structured guidance of the Kiro AI Tool, utilizing Spec Mode for multi-file architecture.
