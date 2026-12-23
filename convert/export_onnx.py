import torch
import sys
import os
from torchvision.models import resnet18

model_path = sys.argv[1]

print("Converting to ONNX:", model_path)

model = resnet18(weights=None)
model.load_state_dict(torch.load(model_path, map_location="cpu", weights_only=True))
model.eval()

dummy_input = torch.randn(1, 3, 224, 224)

os.makedirs("models", exist_ok=True)

torch.onnx.export(
    model,
    dummy_input,
    "models/model.onnx",
    input_names=["input"],
    output_names=["output"]
)

print("ONNX model saved at models/model.onnx")