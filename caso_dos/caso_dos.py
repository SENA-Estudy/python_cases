
# SINTOMA
# Reclamos de nómina cada quincena y reprocesos de pago.

# RAIZ
# El cálculo depende de una persona y no hay una regla fija para los recargos.
# Cada quien liquida las horas extra a mano y aplica los recargos a su manera.



def pago_horas_extra(valor_hora, diurnas, nocturnas):
    """
    1. Recibir el valor de la hora ordinaria, las horas extra diurnas y las nocturnas.
    2. Calcular el pago diurno: valor de la hora × 1,25 × horas diurnas.
    3. Calcular el pago nocturno: valor de la hora × 1,75 × horas nocturnas.
    4. Sumar el pago diurno y el nocturno.
    5. Redondear el total al peso y devolverlo.
    """
    pago_diurno = valor_hora * 1.25 * diurnas
    pago_nocturno = valor_hora * 1.75 * nocturnas
    total = pago_diurno + pago_nocturno
    return round(total)
print(pago_horas_extra(10000, 2, 1))
