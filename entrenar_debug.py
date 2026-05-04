# entrenar_debug.py
from ultralytics import YOLO
import os

os.chdir(r"D:\Proyecto_Logos_OS")

print("PASO 1: Verificando archivos...")

if not os.path.exists("data.yaml"):
    print("❌ No existe data.yaml")
    exit()

print("✅ data.yaml existe")

print("PASO 2: Contando imágenes y etiquetas...")

imagenes = len([f for f in os.listdir("dataset/train/images") if f.endswith(('.jpg', '.png'))])
etiquetas = len([f for f in os.listdir("dataset/train/labels") if f.endswith('.txt')])

print(f"📊 Imágenes: {imagenes}")
print(f"📊 Etiquetas: {etiquetas}")

print("PASO 3: Cargando modelo...")
modelo = YOLO('yolov8n.pt')

print("PASO 4: Iniciando entrenamiento (esto puede tardar)...")
modelo.train(
    data='data.yaml',
    epochs=10,  # Solo 10 para probar rápido
    imgsz=416,  # Tamaño más pequeño para más rapidez
    batch=4,    # Lote más pequeño
    device='cpu',
    workers=0,
    verbose=True
)

print("PASO 5: ¡Entrenamiento completado!")