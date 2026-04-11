import torch
import torch.nn as nn
import torch.optim as optim
from torchvision.models import resnet18, ResNet18_Weights
from utils.data_loader import get_dataloaders
import os

# -------------------------
# CONFIG
# -------------------------
LR = 0.0001
EPOCHS = 20
MODEL_PATH = r"./models/resnet_model.ppth"   
BEST_MODEL_PATH = r"./models/best_model.pth"
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# -------------------------
# LOAD DATA
# -------------------------
train_loader, val_loader, test_loader = get_dataloaders()

# -------------------------
# MODEL
# -------------------------
weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights)
model.fc = nn.Linear(model.fc.in_features, 2)  # 2 classes
model = model.to(DEVICE)

# LOSS AND OPTIMIZER
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=LR)

# -------------------------
# TRACK BEST MODEL
# -------------------------
best_val_acc = 0.0
os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

# -------------------------
# TRAINING LOOP
# -------------------------
for epoch in range(EPOCHS):
    model.train()
    running_loss = 0.0

    for batch_idx, (images, labels) in enumerate(train_loader):
        images, labels = images.to(DEVICE), labels.to(DEVICE)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        running_loss += loss.item()

        if batch_idx % 10 == 0:
            print(f"[Epoch {epoch+1}/{EPOCHS}] Batch {batch_idx}/{len(train_loader)} - Loss: {loss.item():.4f}")

    # -------------------------
    # VALIDATION
    # -------------------------
    model.eval()
    correct, total = 0, 0
    val_loss = 0.0

    with torch.no_grad():
        for images, labels in val_loader:
            images, labels = images.to(DEVICE), labels.to(DEVICE)

            outputs = model(images)
            loss = criterion(outputs, labels)
            val_loss += loss.item()

            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

    val_acc = 100 * correct / total
    val_loss = val_loss / len(val_loader)

    print(f"--- Epoch {epoch+1} Summary ---")
    print(f"Training Loss: {running_loss/len(train_loader):.4f}, Validation Loss: {val_loss:.4f}, Validation Accuracy: {val_acc:.2f}%\n")

    # -------------------------
    # SAVE BEST MODEL ONLY
    # -------------------------
    if val_acc > best_val_acc:
        best_val_acc = val_acc
        torch.save(model.state_dict(), BEST_MODEL_PATH)
        print(f"✅ New best model saved with accuracy: {best_val_acc:.2f}%")

# -------------------------
# LOAD BEST MODEL AFTER TRAINING
# -------------------------
print(f"\nLoading best model with accuracy: {best_val_acc:.2f}%")
model.load_state_dict(torch.load(BEST_MODEL_PATH))

# -------------------------
# SAVE FINAL MODEL
# -------------------------
torch.save(model.state_dict(), MODEL_PATH)
print(f"✅ Final best model saved to {MODEL_PATH}")