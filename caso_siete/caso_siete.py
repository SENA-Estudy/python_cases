
# SINTOMA
# Clientes reciben cobros distintos por el mismo tiempo.

# RAIZ
# La tarifa no está definida con precisión (fracciones, gratuidad, tope)
# ni automatizada: cada cajero cobra según su criterio.

import math


def cobro_parqueadero(minutos, tipo):
    """
    1. Recibir los minutos de permanencia y el tipo de vehículo («carro» o «moto»).
    2. Si son 15 minutos o menos, devolver 0 (es gratis).
    3. Calcular las horas a cobrar redondeando hacia arriba: minutos / 60.
    4. Si es carro, multiplicar las horas por 3.000 y aplicar el tope de 25.000.
    5. Si es moto, multiplicar las horas por 1.500 y aplicar el tope de 12.000.
    6. Devolver el valor a cobrar.
    """
    if minutos <= 15:
        return 0
    horas = math.ceil(minutos / 60)
    if tipo == "carro":
        return min(horas * 3000, 25000)
    return min(horas * 1500, 12000)
print(cobro_parqueadero(75, "carro"))
