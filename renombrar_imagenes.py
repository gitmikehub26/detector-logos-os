# renombrar_imagenes.py
import os

# Ruta donde están las carpetas con imágenes
ruta_base = r"D:\Proyecto_Logos_OS\imagenes_raw"

# Lista de logos
logos = ["kali", "ubuntu", "arch", "debian", "parrot"]

for logo in logos:
    carpeta = os.path.join(ruta_base, logo)
    print(f"\n📁 Procesando {logo}...")
    
    # Verificar si la carpeta existe
    if not os.path.exists(carpeta):
        print(f"   ❌ Carpeta {carpeta} no existe")
        continue
    
    # Obtener todas las imágenes
    imagenes = []
    for archivo in os.listdir(carpeta):
        if archivo.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp')):
            imagenes.append(archivo)
    
    print(f"   ✅ Encontradas {len(imagenes)} imágenes")
    
    # Renombrar cada imagen
    for i, nombre_original in enumerate(imagenes, start=1):
        extension = os.path.splitext(nombre_original)[1]
        nuevo_nombre = f"{logo}_{i:03d}{extension}"
        
        ruta_original = os.path.join(carpeta, nombre_original)
        ruta_nueva = os.path.join(carpeta, nuevo_nombre)
        
        os.rename(ruta_original, ruta_nueva)
    
    print(f"   ✅ {logo} renombrado: {len(imagenes)} imágenes")

print("\n🎉 ¡Todas las imágenes renombradas!")