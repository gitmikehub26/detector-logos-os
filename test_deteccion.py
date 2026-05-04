# test_deteccion.py
import cv2
from ultralytics import YOLO

modelo = YOLO(r"D:\Proyecto_Logos_OS\modelo_logos.pt")  # o modelo_logos.pt

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Mostrar información detallada
    resultados = modelo(frame, conf=0.3, verbose=True)
    
    # Imprimir en consola lo que detecta
    if resultados[0].boxes is not None:
        for caja in resultados[0].boxes:
            clase = int(caja.cls[0])
            conf = float(caja.conf[0])
            nombre = modelo.names[clase]
            print(f"Detectado: {nombre} con confianza: {conf:.2f}")
    
    # Mostrar frame
    cv2.imshow('Test', resultados[0].plot())
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()