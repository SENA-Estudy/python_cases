
# SINTOMA
# Fallas graves esperan detrás de solicitudes menores.

# RAIZ
# No existe una matriz de prioridad basada en impacto y urgencia.
# La cola de la mesa de ayuda se atiende por orden de llegada.



def prioridad_ticket(impacto, urgencia):
    """
    1. Recibir el impacto y la urgencia como texto («alto», «medio» o «bajo»).
    2. Pasar ambos textos a minúsculas para aceptar «Alto» o «ALTO».
    3. Convertir cada texto a puntaje: alto = 3, medio = 2, bajo = 1.
    4. Sumar el puntaje de impacto y el de urgencia.
    5. Si el total es 6, devolver "P1".
    6. Si es 5, devolver "P2".
    7. Si es 4, devolver "P3".
    8. Si es 3 o menos, devolver "P4".
    """
    nivel = {"alto": 3, "medio": 2, "bajo": 1}
    total = nivel[impacto.lower()] + nivel[urgencia.lower()]
    if total >= 6:
        return "P1"
    elif total == 5:
        return "P2"
    elif total == 4:
        return "P3"
    return "P4"
print(prioridad_ticket("alto", "medio"))
