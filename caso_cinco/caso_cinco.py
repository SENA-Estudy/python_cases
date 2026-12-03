
# SINTOMA
# El reporte de ventas no cuadra con el banco.

# RAIZ
# No hay una regla de unicidad para el número de factura ni un formato estándar.
# Hay facturas repetidas: algunas idénticas y otras con espacios o en minúscula.



def eliminar_duplicados(facturas):
    """
    1. Recibir la lista de números de factura.
    2. Crear un conjunto vacío para las facturas ya vistas y una lista vacía para el resultado.
    3. Recorrer cada número de factura en el orden de la lista.
    4. Normalizarlo: quitar espacios al inicio y al final, y pasarlo a mayúsculas.
    5. Si no está en las vistas, agregarlo a las vistas y al resultado.
    6. Si ya estaba, ignorarlo.
    7. Devolver la lista resultado (vacía si la lista de entrada estaba vacía).
    """
    vistas = set()
    unicas = []
    for numero in facturas:
        numero = numero.strip().upper()
        if numero not in vistas:
            vistas.add(numero)
            unicas.append(numero)
    return unicas
print(eliminar_duplicados(["FV-101", "fv-101 ", "FV-102"]))
