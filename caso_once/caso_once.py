
# SINTOMA
# Camiones pagados sin usar o paquetes sin despachar.

# RAIZ
# No existe un algoritmo de asignación de carga que respete
# la capacidad del camión y el orden de la ruta.



def vehiculos_necesarios(pesos, capacidad):
    """
    1. Recibir la lista de pesos de los paquetes y la capacidad de cada camión.
    2. Si algún paquete pesa más que la capacidad, devolver -1.
    3. Empezar con 0 camiones y carga actual 0.
    4. Recorrer los paquetes en el orden de la ruta.
    5. Si no hay camión abierto o el paquete no cabe (carga + peso > capacidad), abrir un camión nuevo con carga 0.
    6. Sumar el peso del paquete a la carga actual.
    7. Devolver el número de camiones (0 si no hay paquetes).
    """
    if any(p > capacidad for p in pesos):
        return -1
    vehiculos = 0
    carga = 0
    for peso in pesos:
        if vehiculos == 0 or carga + peso > capacidad:
            vehiculos += 1
            carga = 0
        carga += peso
    return vehiculos
print(vehiculos_necesarios([300, 400, 200, 500], 1000))
