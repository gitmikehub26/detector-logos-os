# camara_logos.py
from ultralytics import YOLO
import cv2

print("🎯 Detector de Logos OS - mAP50: 96.4%")
print("Presiona 'q' para salir")

# Cargar modelo
model = YOLO(r"D:\Proyecto_Logos_OS\modelo_logos.pt")

# Abrir cámara
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Detectar (confianza 50%)
    results = model(frame, conf=0.5, verbose=False)
    
    # Mostrar
    cv2.imshow('Detector de Logos OS - 96.4% mAP50', results[0].plot())
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()