import matplotlib.pyplot as plt
import numpy as np
import time

def visualize(maze, path, visited, title="Algorithm"):
    rows, cols = len(maze), len(maze[0])
    grid = np.zeros((rows, cols))

    for i in range(rows):
        for j in range(cols):
            if maze[i][j] == "#":
                grid[i][j] = 1  # walls

    plt.ion()
    fig, ax = plt.subplots()

    for node in visited:
        grid[node[0]][node[1]] = 3  # explored
        ax.clear()
        ax.imshow(grid)
        ax.set_title(title + " - Exploring")
        plt.pause(0.01)

    for node in path:
        grid[node[0]][node[1]] = 2  # final path
        ax.clear()
        ax.imshow(grid)
        ax.set_title(title + " - Final Path")
        plt.pause(0.05)

    plt.ioff()
    plt.show()