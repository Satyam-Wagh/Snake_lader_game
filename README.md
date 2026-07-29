# 🐍 Snake and Ladder Game

## About the Game

Snake and Ladder is a classic board game played on a board of 100 cells. Players roll a dice and move forward according to the number obtained. If a player lands on the bottom of a ladder, they climb up to a higher position. If a player lands on the head of a snake, they slide down to a lower position. The objective is to reach the final cell and win the game.

This project simulates the game between **two computer-controlled players**. Dice rolls, player movements, snake and ladder checks, and winner selection are all performed automatically without human interaction.

---

## Algorithm

1. Initialize two players with their starting position at cell 0.
2. Store all snake and ladder positions in a dictionary.
3. Select the current player.
4. Roll the dice randomly (1–6).
5. Move the player according to the dice value.
6. Check whether the player lands on a snake or a ladder.
   - If it is a ladder, move the player upward and give another turn.
   - If it is a snake, move the player downward.
7. Update the player's current position.
8. Check if the player has reached the winning position.
   - If yes, declare the player as the winner and end the game.
   - Otherwise, continue with the next player's turn.
9. Repeat the above steps until a winner is found.
