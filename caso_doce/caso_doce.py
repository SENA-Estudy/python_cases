
# SINTOMA
# El cierre contable se retrasa por la conciliación.

# RAIZ
# El cruce no está definido como un algoritmo:
# no se sabe qué hacer con valores repetidos.



def pendientes_conciliar(banco, contabilidad):
    """
    1. Recibir la lista de valores del banco y la de contabilidad.
    2. Hacer una copia de la lista de contabilidad para ir tachando valores.
    3. Crear una lista vacía de pendientes.
    4. Recorrer cada valor del banco en orden.
    5. Si el valor está en la copia, quitarlo de la copia (se usa una sola vez).
    6. Si no está, agregarlo a pendientes.
    7. Devolver los pendientes en el orden del extracto.
    """
    por_cruzar = list(contabilidad)
    pendientes = []
    for valor in banco:
        if valor in por_cruzar:
            por_cruzar.remove(valor)
        else:
            pendientes.append(valor)
    return pendientes
print(pendientes_conciliar([100, 250, 250, 80], [250, 100]))
