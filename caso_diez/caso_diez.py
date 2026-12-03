
# SINTOMA
# Productos agotados y ventas perdidas.

# RAIZ
# No se calcula un punto de reorden que considere la demanda
# durante el tiempo de entrega del proveedor.



def cantidad_a_pedir(stock, demanda_diaria, dias_entrega, stock_seguridad, stock_max):
    """
    1. Recibir el stock actual, la demanda diaria, los días de entrega, el stock de seguridad y el stock máximo.
    2. Calcular el punto de reorden: demanda diaria × días de entrega + stock de seguridad.
    3. Si el stock es menor o igual al punto de reorden, devolver stock máximo − stock.
    4. Si no, devolver 0.
    """
    punto_reorden = demanda_diaria * dias_entrega + stock_seguridad
    if stock <= punto_reorden:
        return stock_max - stock
    return 0
print(cantidad_a_pedir(50, 10, 3, 20, 200))
