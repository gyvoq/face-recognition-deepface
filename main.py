import os
import threading
import numpy as np
import cv2
from deepface import DeepFace

MODELO = "Facenet"
DETECTOR = "opencv"
LIMIAR = 0.40
CAMERA = 0  # se nao abrir, troque por 0, 2 ou 3

def distancia(a, b):
    a, b = np.array(a), np.array(b)
    return 1 - np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Cadastrar rostos
codigos, nomes = [], []
for arq in os.listdir("rostos"):
    try:
        rep = DeepFace.represent(img_path=f"rostos/{arq}", model_name=MODELO,
                                 detector_backend=DETECTOR)
        codigos.append(rep[0]["embedding"])
        nomes.append(os.path.splitext(arq)[0])
        print(f"Cadastrado: {nomes[-1]}")
    except Exception:
        print(f"Nenhum rosto encontrado em {arq}")

resultados = []
ocupado = False

def analisar(img):
    global resultados, ocupado
    try:
        faces = DeepFace.represent(img_path=img, model_name=MODELO,
                                   detector_backend=DETECTOR)
        novos = []
        for f in faces:
            nome = "Desconhecido"
            if codigos:
                dists = [distancia(f["embedding"], c) for c in codigos]
                if min(dists) < LIMIAR:
                    nome = nomes[dists.index(min(dists))]
            novos.append((f["facial_area"], nome))
        resultados = novos
    except Exception:
        resultados = []
    ocupado = False

# Sem CAP_DSHOW (foi assim que o Iriun abriu antes)
cam = cv2.VideoCapture(CAMERA)
if not cam.isOpened():
    print(f"Camera {CAMERA} nao abriu. Troque o valor de CAMERA.")
    raise SystemExit

print(f"Usando camera {CAMERA}. Aperte Q para sair.")

while True:
    ok, frame = cam.read()
    if not ok:
        break

    if not ocupado:
        ocupado = True
        pequeno = cv2.resize(frame, (0, 0), fx=0.4, fy=0.4)
        threading.Thread(target=analisar, args=(pequeno,), daemon=True).start()

    for area, nome in resultados:
        x, y, w, h = [int(v * 2.5) for v in (area["x"], area["y"], area["w"], area["h"])]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, nome, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Reconhecimento", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()