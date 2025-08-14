import cv2
import torch
from pathlib import Path
from datasets import load_dataset
path = Path('/weights/')
dataset_name = "YOUR_HF_TRAIN_DATASET_NAME"
for file in path.iterdir():
  if file.is_file():
    content = file.read_text(encoding='utf-8')
class Training:
  def train():
    choice = input('Choose the method of training (1 - weights, 2 - dataset from HF):')
    if choice == '1':
      net = cv2.dnn.readNet(content)
      layer_names = net.getLayerNames()
      output_layers = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]
    elif choice == '2':
      for epoch in range(50):
        void = "void"
