from models.resnet_model import get_model
from utils.data_loader import get_dataloaders
import torch
import config

_, _, test_loader = get_dataloaders()

model = get_model()
model.load_state_dict(torch.load(config.MODEL_PATH))
model.eval()