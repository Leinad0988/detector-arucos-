import cv2
import numpy as np
from centro import calcular_centro
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
detector_params = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(aruco_dict, detector_params)
cam = cv2.VideoCapture(0)
marker_size = 100

def calcular_centro(esquinas):
    x_c = int(np.mean(esquinas[:,0]))
    y_c = int(np.mean(esquinas[:,1]))
    return ((x_c), (y_c))
    
while True:
    ret, frame = cam.read()
    if not ret:
        break
    corners, ids, _ = detector.detectMarkers(frame)
    dict_ids = {}
    if ids is not None:
        for e, i in enumerate(ids.flatten()):
            dict_ids[int(i)] = e
        if 0 in dict_ids and 1 in dict_ids and 2 in dict_ids:
            c_1 = calcular_centro(corners[dict_ids[0]][0])
            c_2 = calcular_centro(corners[dict_ids[1]][0])
            c_3 = calcular_centro(corners[dict_ids[2]][0])
           

            cv2.circle(frame, c_3, 3, (0,0,255), 5)
            cv2.line(frame,c_1,c_2, (0,255,0), 2)
            part = 8
            p= []
            for c in range(part + 1):
                t = c / part
                px = int(c_1[0] + (c_2[0] - c_1[0]) * t)
                py = int(c_1[1] + (c_2[1] - c_1[1]) * t)
                p.append((px,py))
                cv2.circle(frame, (px,py),2, (0,0,255), -1)
                cv2.line(frame, c_3, (px,py), (0,0,255), 1)
            s = p[0]
            l = ((c_3[0] - p[0][0])**2 + (c_3[1] - p[0][1])**2) ** 0.5

            for pt in p[1:]:
                dist = (( c_3[0] - pt[0])**2 + (c_3[1] - pt[1])**2) ** 0.5
                if dist < l:
                    l = dist
                    s = pt
            cv2.line(frame, c_3, s, (255,0,0), 2)
    
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)
    cv2.imshow("activar camara", frame)

    if (cv2.waitKey(1) & 0xFF) == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
