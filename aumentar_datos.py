# aumentar_datos.py
import os
import cv2
import numpy as np
from pathlib import Path

# Ruta de tus imágenes originales
ruta_original = r"D:\Proyecto_Logos_OS\imagenes_raw"

# Ruta donde se guardarán las imágenes aumentadas
ruta_aumentada = r"D:\Proyecto_Logos_OS\imagenes_aumentadas"

# Crear carpeta de destino
os.makedirs(ruta_aumentada, exist_ok=True)

# Lista de logos
logos = ["kali", "ubuntu", "arch", "debian", "parrot"]

# Configuración de aumentos
aumentos_config = [
    ("original", lambda img: img, 1.0),           # Original (siempre incluida)
    ("rotar_90", lambda img: cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE), 1.0),
    ("rotar_180", lambda img: cv2.rotate(img, cv2.ROTATE_180), 1.0),
    ("rotar_270", lambda img: cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE), 1.0),
    ("espejo_horizontal", lambda img: cv2.flip(img, 1), 1.0),
    ("espejo_vertical", lambda img: cv2.flip(img, 0), 1.0),
    ("brillo_menos", lambda img: cv2.convertScaleAbs(img, alpha=1, beta=-30), 0.7),  # oscurecer
    ("brillo_mas", lambda img: cv2.convertScaleAbs(img, alpha=1, beta=30), 0.7),      # aclarar
    ("zoom_in", lambda img: zoom_image(img, 1.2), 0.8),        # zoom in
    ("zoom_out", lambda img: zoom_image(img, 0.8), 0.8),       # zoom out
    ("rotar_15", lambda img: rotate_bound(img, 15), 0.7),      # rotación suave
    ("rotar_menos_15", lambda img: rotate_bound(img, -15), 0.7),
    ("escalar_0_8", lambda img: cv2.resize(img, (0,0), fx=0.8, fy=0.8), 0.7),
    ("escalar_1_2", lambda img: cv2.resize(img, (0,0), fx=1.2, fy=1.2), 0.7),
]

def zoom_image(img, factor):
    """Aplica zoom a la imagen"""
    h, w = img.shape[:2]
    new_h, new_w = int(h * factor), int(w * factor)
    img_zoom = cv2.resize(img, (new_w, new_h))
    
    # Recortar al tamaño original
    if factor > 1:
        start_h = (new_h - h) // 2
        start_w = (new_w - w) // 2
        return img_zoom[start_h:start_h+h, start_w:start_w+w]
    else:
        # Para zoom out, agregar bordes negros
        img_resized = cv2.resize(img_zoom, (w, h))
        return img_resized

def rotate_bound(image, angle):
    """Rota imagen sin recortar"""
    (h, w) = image.shape[:2]
    (cX, cY) = (w // 2, h // 2)
    
    M = cv2.getRotationMatrix2D((cX, cY), -angle, 1.0)
    cos = np.abs(M[0, 0])
    sin = np.abs(M[0, 1])
    
    new_w = int((h * sin) + (w * cos))
    new_h = int((h * cos) + (w * sin))
    
    M[0, 2] += (new_w / 2) - cX
    M[1, 2] += (new_h / 2) - cY
    
    return cv2.warpAffine(image, M, (new_w, new_h))

print("="*60)
print("🔄 GENERANDO IMÁGENES AUMENTADAS")
print("="*60)

total_imagenes = 0
total_generadas = 0

for logo in logos:
    carpeta_logo_original = os.path.join(ruta_original, logo)
    carpeta_logo_aumentada = os.path.join(ruta_aumentada, logo)
    
    if not os.path.exists(carpeta_logo_original):
        print(f"❌ Carpeta no encontrada: {logo}")
        continue
    
    os.makedirs(carpeta_logo_aumentada, exist_ok=True)
    
    # Obtener todas las imágenes del logo
    imagenes = [f for f in os.listdir(carpeta_logo_original) 
                if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
    
    print(f"\n📂 Procesando {logo.upper()}: {len(imagenes)} imágenes originales")
    
    contador_generadas = 0
    
    for i, img_nombre in enumerate(imagenes, 1):
        # Cargar imagen
        ruta_img = os.path.join(carpeta_logo_original, img_nombre)
        img = cv2.imread(ruta_img)
        
        if img is None:
            print(f"   ⚠️ Error al leer: {img_nombre}")
            continue
        
        # Aplicar cada aumento
        for nombre_aumento, func, prob in aumentos_config:
            # Si la probabilidad es menor a 1, decidir si aplicar
            if prob < 1.0 and np.random.random() > prob:
                continue
            
            try:
                if nombre_aumento == "original":
                    img_aumentada = img
                else:
                    img_aumentada = func(img)
                
                # Generar nuevo nombre
                nombre_base = os.path.splitext(img_nombre)[0]
                extension = os.path.splitext(img_nombre)[1]
                
                if nombre_aumento == "original":
                    nuevo_nombre = f"{nombre_base}_aumentada_{nombre_aumento}{extension}"
                else:
                    nuevo_nombre = f"{nombre_base}_aumentada_{nombre_aumento}{extension}"
                
                # Guardar imagen aumentada
                ruta_guardar = os.path.join(carpeta_logo_aumentada, nuevo_nombre)
                cv2.imwrite(ruta_guardar, img_aumentada)
                contador_generadas += 1
                
            except Exception as e:
                print(f"   ⚠️ Error con {img_nombre} - {nombre_aumento}: {e}")
        
        if i % 10 == 0:
            print(f"   Procesadas {i}/{len(imagenes)}")
    
    print(f"   ✅ {logo}: {len(imagenes)} originales → {contador_generadas} aumentadas")
    total_imagenes += len(imagenes)
    total_generadas += contador_generadas

print("\n" + "="*60)
print("📊 RESUMEN")
print("="*60)
print(f"📸 Imágenes originales: {total_imagenes}")
print(f"🔄 Imágenes generadas: {total_generadas}")
print(f"📁 Carpeta de salida: {ruta_aumentada}")

print("\n🎨 TIPOS DE AUMENTOS APLICADOS:")
for nombre, _, _ in aumentos_config:
    print(f"   - {nombre}")

print("\n✅ ¡Proceso completado!")