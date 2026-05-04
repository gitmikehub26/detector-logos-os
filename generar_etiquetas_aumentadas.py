# generar_etiquetas_aumentadas.py
import os
import cv2
import numpy as np
from pathlib import Path

# ==================================================
# CONFIGURACIÓN
# ==================================================

# Ruta de las imágenes originales (las que etiquetaste)
ruta_originales = r"D:\Proyecto_Logos_OS\imagenes_raw"

# Ruta de las imágenes aumentadas (las 1,365 que generaste)
ruta_aumentadas = r"D:\Proyecto_Logos_OS\imagenes_aumentadas"

# Ruta donde están las etiquetas originales (las 90 que hiciste en Makesense)
ruta_etiquetas_originales = r"D:\Proyecto_Logos_OS\dataset\train\labels"

# Ruta donde se guardarán las nuevas etiquetas para las aumentadas
ruta_etiquetas_aumentadas = r"D:\Proyecto_Logos_OS\dataset\train\labels_aumentadas"

# Crear carpeta de destino
os.makedirs(ruta_etiquetas_aumentadas, exist_ok=True)

# Lista de logos
logos = ["kali", "ubuntu", "arch", "debian", "parrot"]

print("="*60)
print("🔧 GENERANDO ETIQUETAS PARA IMÁGENES AUMENTADAS")
print("="*60)

# ==================================================
# FUNCIONES PARA TRANSFORMAR COORDENADAS
# ==================================================

def rotar_coordenadas(box, angulo, ancho_original, alto_original):
    """Rota las coordenadas de una bounding box"""
    x_centro, y_centro, ancho, alto = box
    
    # Convertir coordenadas relativas (0-1) a absolutas
    x_abs = x_centro * ancho_original
    y_abs = y_centro * alto_original
    ancho_abs = ancho * ancho_original
    alto_abs = alto * alto_original
    
    # Calcular esquinas
    x1 = x_abs - ancho_abs/2
    y1 = y_abs - alto_abs/2
    x2 = x_abs + ancho_abs/2
    y2 = y_abs + alto_abs/2
    
    # Puntos de la caja
    puntos = np.array([[x1, y1], [x2, y1], [x2, y2], [x1, y2]], dtype=np.float32)
    
    # Matriz de rotación
    centro = (ancho_original/2, alto_original/2)
    matriz = cv2.getRotationMatrix2D(centro, angulo, 1.0)
    
    # Rotar puntos
    puntos_rotados = cv2.transform(puntos.reshape(-1, 1, 2), matriz).reshape(-1, 2)
    
    # Obtener nuevas coordenadas
    x_min = np.min(puntos_rotados[:, 0])
    x_max = np.max(puntos_rotados[:, 0])
    y_min = np.min(puntos_rotados[:, 1])
    y_max = np.max(puntos_rotados[:, 1])
    
    # Calcular nuevo centro, ancho y alto
    nuevo_centro_x = (x_min + x_max) / 2 / ancho_original
    nuevo_centro_y = (y_min + y_max) / 2 / alto_original
    nuevo_ancho = (x_max - x_min) / ancho_original
    nuevo_alto = (y_max - y_min) / alto_original
    
    # Limitar valores entre 0 y 1
    nuevo_centro_x = max(0, min(1, nuevo_centro_x))
    nuevo_centro_y = max(0, min(1, nuevo_centro_y))
    nuevo_ancho = max(0, min(1, nuevo_ancho))
    nuevo_alto = max(0, min(1, nuevo_alto))
    
    return [nuevo_centro_x, nuevo_centro_y, nuevo_ancho, nuevo_alto]

def reflejar_coordenadas(box, tipo, ancho_original, alto_original):
    """Refleja las coordenadas horizontal o verticalmente"""
    x_centro, y_centro, ancho, alto = box
    
    if tipo == 'horizontal':
        nuevo_x = 1 - x_centro
        nuevo_y = y_centro
    elif tipo == 'vertical':
        nuevo_x = x_centro
        nuevo_y = 1 - y_centro
    
    return [nuevo_x, nuevo_y, ancho, alto]

def escalar_coordenadas(box, factor, ancho_original, alto_original):
    """Escala la bounding box"""
    x_centro, y_centro, ancho, alto = box
    
    nuevo_ancho = ancho * factor
    nuevo_alto = alto * factor
    
    # Limitar que no se salga de la imagen
    nuevo_ancho = min(nuevo_ancho, 1)
    nuevo_alto = min(nuevo_alto, 1)
    
    return [x_centro, y_centro, nuevo_ancho, nuevo_alto]

# ==================================================
# CARGAR ETIQUETAS ORIGINALES
# ==================================================

print("\n📂 Cargando etiquetas originales...")

etiquetas_originales = {}
for logo in logos:
    etiquetas_originales[logo] = {}

# Leer todas las etiquetas existentes
for archivo in os.listdir(ruta_etiquetas_originales):
    if not archivo.endswith('.txt'):
        continue
    
    # Extraer logo y número
    nombre = os.path.splitext(archivo)[0]
    partes = nombre.split('_')
    if len(partes) >= 2:
        logo = partes[0]
        numero = '_'.join(partes[1:])  # Para números como 001
        
        # Leer contenido de la etiqueta
        ruta_etiqueta = os.path.join(ruta_etiquetas_originales, archivo)
        with open(ruta_etiqueta, 'r') as f:
            lineas = f.readlines()
        
        boxes = []
        for linea in lineas:
            partes_linea = linea.strip().split()
            if len(partes_linea) >= 5:
                clase = int(partes_linea[0])
                x_c = float(partes_linea[1])
                y_c = float(partes_linea[2])
                w = float(partes_linea[3])
                h = float(partes_linea[4])
                boxes.append([clase, x_c, y_c, w, h])
        
        if logo not in etiquetas_originales:
            etiquetas_originales[logo] = {}
        etiquetas_originales[logo][numero] = boxes

print("✅ Etiquetas originales cargadas")

# ==================================================
# GENERAR ETIQUETAS PARA IMÁGENES AUMENTADAS
# ==================================================

print("\n🔄 Generando etiquetas para imágenes aumentadas...")

total_generadas = 0

for logo in logos:
    carpeta_logo_aumentadas = os.path.join(ruta_aumentadas, logo)
    
    if not os.path.exists(carpeta_logo_aumentadas):
        print(f"   ⚠️ No existe carpeta: {logo}")
        continue
    
    # Obtener todas las imágenes aumentadas de este logo
    imagenes = [f for f in os.listdir(carpeta_logo_aumentadas) 
                if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
    
    print(f"\n📂 Procesando {logo}: {len(imagenes)} imágenes aumentadas")
    
    contador_logo = 0
    
    for img_nombre in imagenes:
        # Extraer información del nombre
        # Formato esperado: logo_numero_aumentada_tipo.jpg
        nombre_sin_ext = os.path.splitext(img_nombre)[0]
        partes = nombre_sin_ext.split('_')
        
        if len(partes) < 3:
            continue
        
        # Identificar el número de imagen original
        # Ej: arch_001_aumentada_rotar_90
        numero_original = partes[1]  # "001"
        tipo_aumento = '_'.join(partes[3:]) if len(partes) > 3 else "original"
        
        # Buscar la etiqueta original correspondiente
        if numero_original not in etiquetas_originales.get(logo, {}):
            # Si no existe, intentar con otro formato
            continue
        
        boxes_originales = etiquetas_originales[logo][numero_original]
        
        # Obtener dimensiones de la imagen
        ruta_img = os.path.join(carpeta_logo_aumentadas, img_nombre)
        img = cv2.imread(ruta_img)
        if img is None:
            continue
        
        alto, ancho = img.shape[:2]
        
        # Aplicar transformación según el tipo de aumento
        boxes_transformados = []
        
        for box in boxes_originales:
            clase, x_c, y_c, w, h = box
            
            if "rotar_90" in tipo_aumento:
                nuevas_coords = rotar_coordenadas([x_c, y_c, w, h], 90, ancho, alto)
            elif "rotar_180" in tipo_aumento:
                nuevas_coords = rotar_coordenadas([x_c, y_c, w, h], 180, ancho, alto)
            elif "rotar_270" in tipo_aumento:
                nuevas_coords = rotar_coordenadas([x_c, y_c, w, h], -90, ancho, alto)
            elif "rotar_15" in tipo_aumento:
                nuevas_coords = rotar_coordenadas([x_c, y_c, w, h], 15, ancho, alto)
            elif "rotar_menos_15" in tipo_aumento:
                nuevas_coords = rotar_coordenadas([x_c, y_c, w, h], -15, ancho, alto)
            elif "espejo_horizontal" in tipo_aumento:
                nuevas_coords = reflejar_coordenadas([x_c, y_c, w, h], 'horizontal', ancho, alto)
            elif "espejo_vertical" in tipo_aumento:
                nuevas_coords = reflejar_coordenadas([x_c, y_c, w, h], 'vertical', ancho, alto)
            elif "zoom_in" in tipo_aumento:
                nuevas_coords = escalar_coordenadas([x_c, y_c, w, h], 1.2, ancho, alto)
            elif "zoom_out" in tipo_aumento:
                nuevas_coords = escalar_coordenadas([x_c, y_c, w, h], 0.8, ancho, alto)
            elif "escalar_0_8" in tipo_aumento:
                nuevas_coords = escalar_coordenadas([x_c, y_c, w, h], 0.8, ancho, alto)
            elif "escalar_1_2" in tipo_aumento:
                nuevas_coords = escalar_coordenadas([x_c, y_c, w, h], 1.2, ancho, alto)
            else:
                # Original o tipo no reconocido
                nuevas_coords = [x_c, y_c, w, h]
            
            boxes_transformados.append([clase] + nuevas_coords)
        
        # Guardar la nueva etiqueta
        nombre_etiqueta = f"{nombre_sin_ext}.txt"
        ruta_guardar = os.path.join(ruta_etiquetas_aumentadas, nombre_etiqueta)
        
        with open(ruta_guardar, 'w') as f:
            for box in boxes_transformados:
                f.write(f"{box[0]} {box[1]:.6f} {box[2]:.6f} {box[3]:.6f} {box[4]:.6f}\n")
        
        contador_logo += 1
        total_generadas += 1
    
    print(f"   ✅ {logo}: {contador_logo} etiquetas generadas")

# ==================================================
# COPIAR ETIQUETAS ORIGINALES Y AUMENTADAS JUNTAS
# ==================================================

print("\n📦 Consolidando todas las etiquetas...")

ruta_final_labels = r"D:\Proyecto_Logos_OS\dataset\train\labels"

# Copiar etiquetas originales (si no están ya)
for archivo in os.listdir(ruta_etiquetas_originales):
    if archivo.endswith('.txt'):
        origen = os.path.join(ruta_etiquetas_originales, archivo)
        destino = os.path.join(ruta_final_labels, archivo)
        if not os.path.exists(destino):
            import shutil
            shutil.copy2(origen, destino)

# Copiar etiquetas aumentadas
import shutil
for archivo in os.listdir(ruta_etiquetas_aumentadas):
    if archivo.endswith('.txt'):
        origen = os.path.join(ruta_etiquetas_aumentadas, archivo)
        destino = os.path.join(ruta_final_labels, archivo)
        shutil.copy2(origen, destino)

# ==================================================
# VERIFICAR RESULTADO FINAL
# ==================================================

print("\n" + "="*60)
print("📊 VERIFICACIÓN FINAL")
print("="*60)

total_etiquetas = len([f for f in os.listdir(ruta_final_labels) if f.endswith('.txt')])

# Contar por logo
for logo in logos:
    cantidad = len([f for f in os.listdir(ruta_final_labels) if f.startswith(logo) and f.endswith('.txt')])
    print(f"   {logo}: {cantidad} etiquetas")

print(f"\n📄 TOTAL DE ETIQUETAS: {total_etiquetas}")
print("="*60)

print("\n✅ ¡PROCESO COMPLETADO!")
print("🎯 Ahora tienes todas las etiquetas para entrenar")