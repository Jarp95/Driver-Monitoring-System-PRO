import cv2
import dlib
import time
from scipy.spatial import distance

# ============ FUNCIONES ============
def calcular_EAR(ojo):
    A = distance.euclidean(ojo[1], ojo[5])
    B = distance.euclidean(ojo[2], ojo[4])
    C = distance.euclidean(ojo[0], ojo[3])
    ear = (A + B) / (2.0 * C)
    return ear

# ============ CONFIG ============
EAR_UMBRAL = 0.25
FRAMES_CONSECUTIVOS = 20

contador = 0

# ============ MODELOS ============
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# Índices de ojos
ojo_izq = list(range(36, 42))
ojo_der = list(range(42, 48))

# ============ VIDEO ============
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rostros = detector(gray)

    for rostro in rostros:
        shape = predictor(gray, rostro)

        puntos = []
        for i in range(68):
            puntos.append((shape.part(i).x, shape.part(i).y))

        ojoIzq = [puntos[i] for i in ojo_izq]
        ojoDer = [puntos[i] for i in ojo_der]

        ear_izq = calcular_EAR(ojoIzq)
        ear_der = calcular_EAR(ojoDer)

        ear = (ear_izq + ear_der) / 2.0

        if ear < EAR_UMBRAL:
            contador += 1

            if contador >= FRAMES_CONSECUTIVOS:
                cv2.putText(frame, "DROWSINESS ALERT!", (50,50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
        else:
            contador = 0

        cv2.putText(frame, f'EAR: {ear:.2f}', (300,30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.imshow("Driver Monitoring", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()