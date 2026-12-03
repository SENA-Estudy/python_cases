
# SINTOMA
# las facturas con más de 90 días de mora siguen aumentando y algunas ya son difíciles de recuperar.

# RAIZ
# no hay una regla que diga a quién llamar primero. 
# El equipo llama a los clientes en el orden en que aparecen en el Excel, no según la urgencia de cada deuda.



def clasificar_cartera(dias_mora):
    """
    1. Recibir los días de mora de la factura.
    2. Si los días son 0 o menos, devolver "Al día".
    3. Si no, si son 30 o menos, devolver "1-30 días".
    4. Si no, si son 60 o menos, devolver "31-60 días".
    5. Si no, si son 90 o menos, devolver "61-90 días".
    6. En cualquier otro caso, devolver "Más de 90 días".
    """
    if dias_mora <= 0:
        return "Al día"
    elif dias_mora <= 30:
        return "1-30 días"
    elif dias_mora <= 60:
        return "31-60 días"
    elif dias_mora <= 90:
        return "61-90 días"
    return "Más de 90 días"
print(clasificar_cartera(45))