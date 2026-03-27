import torch
import torch.nn as nn
from torchvision.models import resnet18, ResNet18_Weights
from utils.data_loader import get_dataloaders
from sklearn.metrics import confusion_matrix, classification_report
import numpy as np

# -------------------------
# CONFIG
# -------------------------
MODEL_PATH = r"F:\BeeNet\BeeNet\models\resnet_model.pth"
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# -------------------------
# LOAD DATA
# -------------------------
_, _, test_loader = get_dataloaders()

# -------------------------
# MODEL
# -------------------------
weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights)
model.fc = nn.Linear(model.fc.in_features, 2)  # 2 classes
model = model.to(DEVICE)

# Load trained weights
model.load_state_dict(torch.load(MODEL_PATH))
model.eval()

# -------------------------
# EVALUATE
# -------------------------
all_labels = []
all_preds = []

with torch.no_grad():
    for images, labels in test_loader:
        images, labels = images.to(DEVICE), labels.to(DEVICE)
        outputs = model(images)
        _, preds = torch.max(outputs, 1)
        all_labels.extend(labels.cpu().numpy())
        all_preds.extend(preds.cpu().numpy())

# Compute accuracy
accuracy = np.mean(np.array(all_preds) == np.array(all_labels)) * 100
print(f"Test Accuracy: {accuracy:.2f}%")

# Confusion matrix
cm = confusion_matrix(all_labels, all_preds)
print("\nConfusion Matrix:")
print(cm)

# Classification report
print("\nClassification Report:")
print(classification_report(all_labels, all_preds, target_names=["Honeybee", "Bumblebee"]))