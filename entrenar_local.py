# entrenar_local.py
import sys
import datetime

# Crear archivo de log
log_file = open(f"entrenamiento_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.log", "w")

# Redirigir stdout
sys.stdout = log_file

from ultralytics import YOLO
import os

os.chdir(r"D:\Proyecto_Logos_OS")

print("="*60)
print("🚀 ENTRENANDO MODELO DE LOGOS OS")
print("="*60)

# Verificar dataset
imagenes = len(os.listdir("dataset/train/images"))
etiquetas = len(os.listdir("dataset/train/labels"))

print(f"📸 Imágenes: {imagenes}")
print(f"🏷️ Etiquetas: {etiquetas}")

# Crear archivo data.yaml
data_yaml = """path: D:/Proyecto_Logos_OS/dataset
train: train/images
val: train/images

nc: 5
names:
  0: kali
  1: ubuntu
  2: arch
  3: debian
  4: parrot
"""

with open("data.yaml", "w") as f:
    f.write(data_yaml)

print("✅ data.yaml creado")

# Cargar modelo
model = YOLO('yolov8n.pt')

# Entrenar con mejor configuración para tu CPU
results = model.train(
    data='data.yaml',
    epochs=100,          # 100 ciclos para mejor precisión
    imgsz=416,           # Tamaño más pequeño = más rápido
    batch=8,             # Lote pequeño para CPU
    device='cpu',        # Usar CPU
    workers=0,           # Evita problemas en Windows
    patience=15,         # Detiene si no mejora en 15 épocas
    save=True,
    verbose=True
)

print("="*60)
print("✅ ENTRENAMIENTO COMPLETADO")
print("="*60)