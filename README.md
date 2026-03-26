🚗 Driver Monitoring System PRO
Sistema avanzado de monitoreo del conductor en tiempo real utilizando visión artificial e inteligencia artificial. Detecta fatiga, distracción y uso de celular para mejorar la seguridad al conducir.

🧠 Características
👁️ Detección de somnolencia
Análisis del EAR (Eye Aspect Ratio)
Detección dinámica del cierre de ojos
Sistema de calibración automática
📱 Detección de uso de celular
Basado en YOLOv8
Filtrado por posición respecto al rostro
🎯 Detección de distracción
Seguimiento de la posición del rostro
Evaluación del enfoque del conductor
📊 Sistema de métricas
Cálculo de nivel de atención en tiempo real
Monitoreo continuo del comportamiento
🖥️ Interfaz estilo ADAS
Indicadores visuales de fatiga y distracción
Estado del conductor en tiempo real
Diseño tipo vehículo inteligente
🛠️ Tecnologías utilizadas
OpenCV
MediaPipe
YOLOv8
Ultralytics
Python
⚙️ Instalación
Clona este repositorio:
git clone https://github.com/tu-usuario/driver-monitoring-system.git
cd driver-monitoring-system
Instala las dependencias:
pip install opencv-python mediapipe ultralytics numpy
Descarga el modelo YOLOv8 (si no se descarga automáticamente):
yolo detect predict model=yolov8s.pt
▶️ Uso

Ejecuta el sistema con:

python main.py

Presiona ESC para salir.

🧪 Funcionamiento

El sistema combina múltiples técnicas:

Face Mesh (MediaPipe):
Detecta puntos faciales
Calcula el EAR para evaluar fatiga
YOLOv8:
Detecta objetos en tiempo real (celular)
Lógica inteligente:
Suavizado de datos (deque)
Derivada del EAR (detección dinámica)
Calibración automática del usuario
📈 Métricas
ATENTO 🟢 → Conducción normal
ALERTA 🔴 → Posible somnolencia
CELULAR 🔴 → Uso de teléfono detectado
DISTRAIDO 🔵 → Mirada fuera del camino
🚀 Posibles mejoras
🔊 Alertas de sonido en tiempo real
📱 Integración con app móvil
☁️ Envío de datos a la nube
🤖 Entrenamiento de modelo personalizado
🚘 Integración con sistemas reales de vehículos
📸 Demo (opcional)

Puedes añadir aquí un GIF o video del sistema funcionando 👇

![demo](ruta-a-tu-gif.gif)
👨‍💻 Autor

Desarrollado por Jason Rodríguez
Proyecto enfocado en visión artificial, robótica y sistemas inteligentes.

⭐ Apóyame

Si te gusta este proyecto:

Dale ⭐ al repositorio
Compártelo
Sígueme para más proyectos de robótica 🤖

💡 Este proyecto es ideal para aplicaciones en seguridad vehicular, investigación y desarrollo de sistemas ADAS.
