import torch
from torchvision.models import resnet18


model = resnet18(weights=None)
torch.save(model.state_dict(), "resnet18.pt")