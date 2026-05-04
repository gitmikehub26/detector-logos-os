# entrenar_logos.py
from ultralytics import YOLO
import os

# Cambiar al directorio del proyecto
os.chdir(r"D:\Proyecto_Logos_OS")

print("="*60)
print("🎯 ENTRENAMIENTO DE DETECTOR DE LOGOS DE SO")
print("="*60)

# Verificar que existe el archivo data.yaml
if not os.path.exists("data.yaml"):
    print("❌ ERROR: No se encuentra data.yaml")
    print(r"📁 Crea el archivo data.yaml en D:\Proyecto_Logos_OS")
    exit()

# Contar imágenes y etiquetas
imagenes = len([f for f in os.listdir("dataset/train/images") if f.endswith(('.jpg', '.png'))])
etiquetas = len([f for f in os.listdir("dataset/train/labels") if f.endswith('.txt')])

print(f"📊 Imágenes encontradas: {imagenes}")
print(f"📊 Etiquetas encontradas: {etiquetas}")

if imagenes != etiquetas:
    print(f"⚠️ ADVERTENCIA: {imagenes - etiquetas} imágenes no tienen etiqueta")
    print("Continúa de todas formas, pero el rendimiento será mejor si todas están etiquetadas")

# Cargar modelo preentrenado
print("\n🚀 Cargando modelo YOLOv8 preentrenado...")
modelo = YOLO('yolov8n.pt')  # 'n' = nano (rápido), puedes usar 's' (small) para más precisión

# Entrenar el modelo con tus logos
print("\n📚 Comenzando entrenamiento personalizado...")
print("⏱️ Esto puede tomar 30 minutos a 2 horas dependiendo de tu PC")
print("   Verás números en pantalla, es normal\n")

resultados = modelo.train(
    data='data.yaml',        # Archivo con las clases
    epochs=50,               # 50 ciclos (puedes aumentar a 100 para mejor precisión)
    imgsz=640,               # Tamaño de las imágenes
    batch=8,                 # Imágenes por lote (reduce a 4 si hay errores de memoria)
    device='cpu',            # Usa 'cuda' si tienes GPU NVIDIA
    workers=0,               # Evita problemas en Windows
    patience=10,             # Detiene si no mejora en 10 épocas
    save=True,               # Guarda el mejor modelo
    verbose=True             # Muestra el progreso
)

print("\n" + "="*60)
print("✅ ¡ENTRENAMIENTO COMPLETADO!")
print("="*60)
print(f"📁 Mejor modelo guardado en: {resultados.best}")
print(f"📁 Ruta completa: runs/detect/train/weights/best.pt")

# Guardar la ruta del modelo para usarla después
with open("ruta_modelo.txt", "w") as f:
    f.write(str(resultados.best))

print("\n🎯 Para usar tu modelo entrenado con la cámara, ejecuta:")
print("   python camara_logos.py")