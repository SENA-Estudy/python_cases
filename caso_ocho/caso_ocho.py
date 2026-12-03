
# SINTOMA
# Correos que rebotan y mensajes que no llegan.

# RAIZ
# El formulario de registro no valida los datos al momento de capturarlos.
# Limpiar la base cada mes no ataca la causa.



def validar_cliente(nombre, correo, celular):
    """
    1. Recibir el nombre, el correo y el celular como texto.
    2. Crear una lista vacía de errores.
    3. Si el nombre está vacío o es solo espacios, agregar "nombre vacío".
    4. Si el correo no tiene «@» o no hay un punto después del «@», agregar "correo inválido".
    5. Si el celular no tiene exactamente 10 dígitos o no empieza por 3, agregar "celular inválido".
    6. Devolver la lista de errores (vacía si todo está bien).
    """
    errores = []
    if not nombre.strip():
        errores.append("nombre vacío")
    if "@" not in correo or "." not in correo.split("@")[-1]:
        errores.append("correo inválido")
    if not (len(celular) == 10 and celular.isdigit() and celular[0] == "3"):
        errores.append("celular inválido")
    return errores
print(validar_cliente("Ana", "ana@correo.com", "3001234567"))
