# organizar_imagenes.py
import os
import shutil

# Ruta de tu proyecto
ruta_base = r"D:\Proyecto_Logos_OS"

# Diccionario de logos y sus carpetas
logos = {
    "kali": os.path.join(ruta_base, "imagenes_raw", "kali"),
    "parrot": os.path.join(ruta_base, "imagenes_raw", "parrot"),
    "ubuntu": os.path.join(ruta_base, "imagenes_raw", "ubuntu"),
    "arch": os.path.join(ruta_base, "imagenes_raw", "arch"),
    "debian": os.path.join(ruta_base, "imagenes_raw", "debian")
}

# Carpetas de destino
destino_imagenes = os.path.join(ruta_base, "dataset", "train", "images")
destino_etiquetas = os.path.join(ruta_base, "dataset", "train", "labels")

# Crear carpetas si no existen
os.makedirs(destino_imagenes, exist_ok=True)
os.makedirs(destino_etiquetas, exist_ok=True)

print("="*60)
print("📸 ORGANIZADOR DE IMÁGENES Y ETIQUETAS")
print("="*60)

# Contador global
total_imagenes = 0

# Procesar cada logo
for logo, carpeta_logo in logos.items():
    print(f"\n📂 Procesando: {logo.upper()}")
    
    # Verificar que la carpeta existe
    if not os.path.exists(carpeta_logo):
        print(f"   ❌ Carpeta no encontrada: {carpeta_logo}")
        continue
    
    # Obtener todas las imágenes
    imagenes = []
    for archivo in os.listdir(carpeta_logo):
        if archivo.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.tiff')):
            imagenes.append(archivo)
    
    if len(imagenes) == 0:
        print(f"   ⚠️ No hay imágenes en esta carpeta")
        continue
    
    print(f"   ✅ Encontradas {len(imagenes)} imágenes")
    
    # Procesar cada imagen
    for i, nombre_original in enumerate(imagenes, start=1):
        # Crear nombre único
        nuevo_nombre = f"{logo}_{i:03d}{os.path.splitext(nombre_original)[1]}"
        
        # Rutas completas
        ruta_original = os.path.join(carpeta_logo, nombre_original)
        ruta_destino = os.path.join(destino_imagenes, nuevo_nombre)
        
        # Copiar imagen con nombre nuevo
        shutil.copy2(ruta_original, ruta_destino)
        
        # Buscar si existe una etiqueta con el mismo nombre original
        nombre_sin_extension = os.path.splitext(nombre_original)[0]
        etiqueta_original = os.path.join(carpeta_logo, f"{nombre_sin_extension}.txt")
        etiqueta_alternativa = os.path.join(ruta_base, "dataset", "train", "labels", f"{nombre_sin_extension}.txt")
        
        # Si existe etiqueta, copiarla con el nuevo nombre
        if os.path.exists(etiqueta_original):
            etiqueta_destino = os.path.join(destino_etiquetas, f"{logo}_{i:03d}.txt")
            shutil.copy2(etiqueta_original, etiqueta_destino)
            print(f"   📝 {nombre_original} → {nuevo_nombre} (con etiqueta)")
        elif os.path.exists(etiqueta_alternativa):
            etiqueta_destino = os.path.join(destino_etiquetas, f"{logo}_{i:03d}.txt")
            shutil.copy2(etiqueta_alternativa, etiqueta_destino)
            print(f"   📝 {nombre_original} → {nuevo_nombre} (con etiqueta encontrada)")
        else:
            print(f"   🖼️ {nombre_original} → {nuevo_nombre} (sin etiqueta)")
        
        total_imagenes += 1

print("\n" + "="*60)
print("✅ ¡PROCESO COMPLETADO!")
print("="*60)
print(f"📊 Total de imágenes procesadas: {total_imagenes}")
print(f"📁 Imágenes en: {destino_imagenes}")
print(f"📁 Etiquetas en: {destino_etiquetas}")
print("\n⚠️ IMPORTANTE: Si te faltan etiquetas, debes generarlas con Makesense.ai")