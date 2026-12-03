
# SINTOMA
# Aparecen productos vencidos a la venta.

# RAIZ
# No existe una lista diaria, ordenada por urgencia, de los lotes que deben retirarse.
# Los auxiliares revisan fechas a ojo, pasillo por pasillo.



def lotes_para_retirar(lotes):
    """
    1. Recibir la lista de lotes como tuplas (código, días para vencer).
    2. Crear una lista vacía de lotes a retirar.
    3. Recorrer cada lote.
    4. Si le quedan 7 días o menos (los vencidos tienen días negativos), guardarlo como (días, código).
    5. Ordenar los lotes a retirar de menos días a más días.
    6. Devolver solo los códigos, en ese orden.
    """
    retirar = []
    for codigo, dias in lotes:
        if dias <= 7:
            retirar.append((dias, codigo))
    retirar.sort()
    return [codigo for dias, codigo in retirar]
print(lotes_para_retirar([("L1", 20), ("L2", 3), ("L3", -1)]))
