import cv2
import numpy as np
import os

def split_image(img, grid=3):
    h, w = img.shape[:2]
    ph, pw = h // grid, w // grid
    pieces = []

    for i in range(grid):
        for j in range(grid):
            piece = img[i*ph:(i+1)*ph, j*pw:(j+1)*pw]
            pieces.append(piece)

    return pieces

def edge_similarity(p1, p2, direction):
    if direction == "right":
        edge1 = p1[:, -1]
        edge2 = p2[:, 0]
    elif direction == "bottom":
        edge1 = p1[-1, :]
        edge2 = p2[0, :]
    else:
        return 1e9

    return np.sum((edge1 - edge2) ** 2)

def reconstruct(pieces, grid=3):
    n = len(pieces)
    used = [False] * n
    result = [[None]*grid for _ in range(grid)]

    result[0][0] = pieces[0]
    used[0] = True

    for i in range(grid):
        for j in range(grid):
            if i == 0 and j == 0:
                continue

            best_idx = -1
            best_score = 1e18

            for k in range(n):
                if used[k]:
                    continue

                score = 0

                if j > 0:
                    score += edge_similarity(result[i][j-1], pieces[k], "right")

                if i > 0:
                    score += edge_similarity(result[i-1][j], pieces[k], "bottom")

                if score < best_score:
                    best_score = score
                    best_idx = k

            result[i][j] = pieces[best_idx]
            used[best_idx] = True

    rows = []
    for i in range(grid):
        rows.append(np.hstack(result[i]))

    return np.vstack(rows)

def solve_puzzle(image_path):
    img = cv2.imread(image_path)

    pieces = split_image(img, 3)

    # simulate shuffled puzzle
    np.random.shuffle(pieces)

    solved = reconstruct(pieces, 3)

    output_path = "uploads/output.png"
    cv2.imwrite(output_path, solved)

    return output_path