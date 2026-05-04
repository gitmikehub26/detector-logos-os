\# 🖥️ Detector de Logos de Sistemas Operativos



> Detección en tiempo real de logos de Kali Linux, Ubuntu, Arch Linux, Debian y Parrot OS usando YOLOv8



\## 📊 Resultados



| Métrica | Valor |

|---------|-------|

| \*\*mAP50\*\* | \*\*96.4%\*\* |

| Precisión | 94.6% |

| Recall | 90.8% |

| Imágenes entrenamiento | 1,365 |

| Etiquetas | 1,134 |



\## 🎯 Clases detectadas



| ID | Logo |

|----|------|

| 0 | Kali Linux |

| 1 | Ubuntu |

| 2 | Arch Linux |

| 3 | Debian |

| 4 | Parrot OS |



\## 🚀 Instalación



```bash

\# Clonar repositorio

git clone https://github.com/gitmikehub26/detector-logos-os.git


cd detector-logos-os



\# Crear entorno virtual

python -m venv yolo\_env



\# Activar entorno (Windows)

yolo\_env\\Scripts\\activate



\# Instalar dependencias

pip install ultralytics opencv-python



\# Ejecutar detector

python camara\_logos.py



📈 Evolución del entrenamiento

Época	mAP50

1	48.0%

24	87.3%

48	96.4%

📝 Licencia

MIT



👤 Autor

Jeimy Lorena Niño Correa

Miguel Angel Martin Bustos

