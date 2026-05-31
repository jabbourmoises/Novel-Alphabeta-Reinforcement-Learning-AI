This project implements an Othello-playing engine that uses a combination of pattern-recognition neural networks and game tree search algorithms to evaluate board states and make highly competitive moves.

TRAINING:

The training pipeline uses self-play combined with look-ahead tree search to teach the system how to accurately evaluate the strength of any given Othello board position.

Instead of relying on a single general network, the system initializes three distinct neural networks. Each network specializes in a specific phase of the match, divided by the number of empty squares remaining on the board (early game, mid game, and late game). This division allows the AI to adapt its strategy as the board fills up.

During training, the AI plays complete games against itself. For every turn, the system extracts specialized geometric features from the board layout. These features focus on high-value zones such as horizontal rows, vertical columns, edges, and corners, alongside a mobility score that checks the difference between available moves for both players.

The engine uses a look-ahead tree search algorithm to calculate an optimized target score for the current position. The raw board features are then passed through the neural network to produce a predicted score. The system calculates the mathematical error between the network's prediction and the search algorithm's calculated target. Using backpropagation, the script applies gradient descent to adjust the internal weights and biases, minimizing the prediction error. As self-play continues over thousands of iterations, these updated parameters are periodically saved to disk as compressed files to lock in the learning progress.

RUNNING:
The primary script used to execute the trained AI in an actual match or tournament environment is the strategy player file, which typically maps to OTHELLO.py, it can be used against other Othello AI's in my previous project avalable in my Github.