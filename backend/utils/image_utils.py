import cv2

def split_image(img, grid_size=3):
    h, w, _ = img.shape
    pieces = []

    ph, pw = h // grid_size, w // grid_size

    for i in range(grid_size):
        for j in range(grid_size):
            piece = img[i*ph:(i+1)*ph, j*pw:(j+1)*pw]
            pieces.append(piece)

    return pieces