# Carrot Quest

## Demo
Demo Video: <https://youtu.be/STrZC9kFIi4>

## Github Repository
Github Repo: <https://github.com/acomp228/ANGM-2305-Final-Project>

## Description
Carrot Quest is a prototype grid-based puzzle game! You play as a rabbit who has to find his way through a maze, avoid running into
the patrolling foxes, and collect all of the carrots to complete the level. The entirety of the game logic is housed within the
project.py python file. Using the pygame library, I utilized several classes; one for the player character, one for the enemies,
one for the collectibles, and even one for the Enemy Movement behavior. The gameplay loop is contained within the main function, with
references to all of the classes and functions needed to update the game state happening within. The only files outside of the project.py
that are utilized in the game are the PNGs used as the images for the player, enemy, and collectible Sprites.

The three main classes (Character, Enemy, & Collectibles) each use the Sprite module in pygame. This was neccesary to determine collision
between these classes, which was the primary gameplay feature. I had to designate rect's for each instance of these classes, and then
moved the rects based on player input. The player has the ability to move up, down, left, or right, depending on arrow key input. Enemies
move based on the same inputs, but instead of moving in a different direction, every movement input moves them to the next coordinates on
a list of coordinates. Both players and enemies move 100 pixels in whatever direction with each input, giving the impression that they are
specifically moving to a new grid space with each movement, like pieces on a board game. I also gave each of the surfaces that make up the
"level geometry" a rect, which I then compiled into a list called "walkable_surfaces". I then ran a test every time the player moved to see
if they had landed on a walkable surface or not. If not, they moved back to their original position, and enemies were not told to move, ensuring
that players effectively cannot leave the active game area. 

The player "wins" the game by collecting all of the carrots on the map, which increment a variable that when it reaches the total number of collectibles
in a level, triggers specific "win_game" logic in the main function. The player loses the game by colliding with an enemy. Since both the enemies and players
are moving by distances of 100, I could not utilize a simple collision detection, as they didn't actually touch each other. Instead I utilized a line trace from 
the players original position and the new position 100 pixels away. If that line collided with an enemy after movement, meaning that the player and enemy had 
passed each other, that was counted as the collision to lose the game. Both winning and losing the game resets the level back to it's original state, as there
is currently only one playable level.

The main thing I would love to improve on in Carrot Quest is expanding the game to include more levels, and more complex level design. This prototype
mainly functions as a proof of concept - All of the features are present and working. However, it is not the most challenging or creative game design,
and features only one level. In the future, I would love to return to this game and add a system for progression. Create a system where once you have
beaten level 1 you spawn into level 2, and once you have beaten level 2 you spawn into level 3 and so on. I would love to experiment with different maze
configurations and more challenging enemy paths, that really force the player to be creative and problem solve in order to avoid all the enemies and collect
all the Collectibles. I also would love to experiment with smooth motion for both the players and enemies. Maybe I could separate out the enemy movement from
the player movement, and have it play more like a traditional 2D game. However, I am extremely proud of what I have put together for this project, as it forced
me to research and learn tons of new functionality within the pygame library and challenged me to think creatively on how best to apply all that I had learned
to achieve the expected gameplay results.

