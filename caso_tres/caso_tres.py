
# SINTOMA
# La auditoría vuelve a encontrar claves débiles aunque se pidió cambiarlas.

# RAIZ
# El sistema no valida la clave al momento de crearla.
# Pedir «tener cuidado» no ataca la causa.



def clave_segura(clave):
    """
    1. Recibir la clave que el usuario quiere registrar.
    2. Si tiene menos de 8 caracteres, devolver False.
    3. Revisar si tiene al menos una letra mayúscula.
    4. Revisar si tiene al menos una letra minúscula.
    5. Revisar si tiene al menos un número.
    6. Devolver True solo si cumple las tres revisiones; si falla alguna, False.
    """
    if len(clave) < 8:
        return False
    tiene_mayus = any(c.isupper() for c in clave)
    tiene_minus = any(c.islower() for c in clave)
    tiene_digito = any(c.isdigit() for c in clave)
    return tiene_mayus and tiene_minus and tiene_digito
print(clave_segura("Bodega2026"))
