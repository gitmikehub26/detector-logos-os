# entrenar_simple.py
from ultralytics import YOLO
import os
os.chdir(r"D:\Proyecto_Logos_OS")

print("=== INICIANDO ENTRENAMIENTO SIMPLIFICADO ===")

# Cargar modelo
modelo = YOLO('yolov8n.pt')

# Entrenamiento CONFIGURACIÓN MÍNIMA (para probar)
resultados = modelo.train(
    data='data.yaml',
    epochs=5,           # Solo 5 épocas para prueba rápida
    imgsz=320,          # Tamaño más pequeño
    batch=4,            # Lote pequeño
    device='cpu',
    workers=0,          # Sin workers adicionales (más estable)
    verbose=True,
    exist_ok=True       # Sobrescribe si existe
)

print("=== ENTRENAMIENTO COMPLETADO ===")
print(f"Modelo guardado en: {resultados.best}")