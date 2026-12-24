import io
import torch
import torch.nn as nn
from PIL import Image, UnidentifiedImageError
from torchvision import transforms
from torchvision.models import resnet50
from fastapi import  HTTPException


classes = ["CNV", "DME", "DRUSEN", "NORMAL"]

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
img_scale = 284


# Предобработка без аугментаций
val_transforms = transforms.Compose([
    transforms.Resize((img_scale, img_scale)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])

def load_model(checkpoint_path):
    """
    Загружает обученную модель ResNet50 и переводит ее в режим инференса
    """
    model = resnet50(weights=None)
    model.fc = nn.Sequential(   # заменяем выходной слой ResNet50 под наши 4 класса
        nn.Dropout(0.3),
        nn.Linear(model.fc.in_features, 4)
    )

    model.load_state_dict(
        torch.load(
            checkpoint_path,
            map_location="cpu",
            weights_only=True
        )
    )

    model = model.to(device)
    model.eval()
    return model

def predict_image(model, image_bytes):
    """Определяем класс загруженного снимка (по байтам) и возвращаем вероятность по всем классам"""
    try:
       # открываем изображение из байтов как виртуальный файл и переводим в RGB
       image = Image.open(io.BytesIO(image_bytes)).convert("RGB") 
    except UnidentifiedImageError:
       raise HTTPException(status_code=400, detail='Файл изображения некорректный')

    # нормализуем снимок, упаковываем в пачку (батч) из 1 картинки и отправляем на девайс
    tensor = val_transforms(image).unsqueeze(0).to(device) 

    with torch.no_grad():
        # прогоняем через модель, считаем вероятности и распаковываем из батча
        probs = torch.softmax(model(tensor), dim=1)[0]
        pred_idx = int(probs.argmax().item()) # берем индекс лучшего класса

    return {
        "predicted_class": classes[pred_idx],
        "confidence": round(float(probs[pred_idx].item()), 4),
        "probabilities": {
            cls_name: round(float(probs[i].item()), 4)
            for i, cls_name in enumerate(classes)
        }
    }