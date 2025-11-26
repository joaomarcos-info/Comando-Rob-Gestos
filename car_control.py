import cv2
from cvzone.HandTrackingModule import HandDetector
from gestures import GESTURES
import controller
import time

detector = HandDetector(detectionCon=0.8, maxHands=1)

video = cv2.VideoCapture(0)

ultimo_comando = None
ultima_vez = 0

while True:
    ret, frame = video.read()
    frame = cv2.flip(frame, 1)

    hands, img = detector.findHands(frame)

    if hands:
        lmList = hands[0]
        fingerUp = tuple(detector.fingersUp(lmList))  # transforma em tupla

        # se o gesto existe no mapa
        if fingerUp in GESTURES:
            comando = GESTURES[fingerUp]
        else:
            comando = "parar"

        cv2.putText(frame, f"Comando: {comando}", (300, 460),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        agora = time.time()

        # envia comando somente se:
        # - ele mudou
        # - ou passou 0.3s (para sinal contínuo)
        if comando != ultimo_comando or (agora - ultima_vez) > 0.2:
            controller.send(comando, ms=200)
            ultimo_comando = comando
            ultima_vez = agora

    else:
        # se perdeu a mão: parar
        if ultimo_comando != "parar":
            controller.send("parar")
            ultimo_comando = "parar"

    cv2.imshow("Car Controller", frame)

    k = cv2.waitKey(1)
    if k == ord("k"):
        break

video.release()
cv2.destroyAllWindows()
