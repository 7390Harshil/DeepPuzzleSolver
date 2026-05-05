import torch
from torch.utils.data import DataLoader
from model import PuzzleNet

model = PuzzleNet()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
loss_fn = torch.nn.CrossEntropyLoss()

# Assume dataset gives (image_piece, correct_position)
for epoch in range(10):
    for img, label in train_loader:
        output = model(img)
        loss = loss_fn(output, label)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

torch.save(model.state_dict(), "weights.pth")