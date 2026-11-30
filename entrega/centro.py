import numpy as np
def calcular_centro(esquinas):
    x_c = int(np.mean(esquinas[:,0]))
    y_c = int(np.mean(esquinas[:,1]))
    
    return ((x_c), (y_c))