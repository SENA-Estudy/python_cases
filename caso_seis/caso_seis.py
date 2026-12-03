
# SINTOMA
# Reclamos por descuentos de retardos injustos o inconsistentes.

# RAIZ
# La regla de tolerancia existe en el reglamento, pero no se aplica
# de forma automática y uniforme: cada analista la interpreta a su manera.



def minutos_tarde(hora_entrada, hora_llegada, tolerancia=5):
    """
    1. Recibir la hora de entrada, la hora de llegada («HH:MM») y la tolerancia (5 por defecto).
    2. Separar horas y minutos de cada hora con split(":").
    3. Convertir cada hora a minutos desde la medianoche: horas × 60 + minutos.
    4. Calcular el retraso: minutos de llegada − minutos de entrada.
    5. Si el retraso es menor o igual a la tolerancia (incluye llegar antes), devolver 0.
    6. Si no, devolver todos los minutos de retraso.
    """
    h1, m1 = hora_entrada.split(":")
    h2, m2 = hora_llegada.split(":")
    entrada = int(h1) * 60 + int(m1)
    llegada = int(h2) * 60 + int(m2)
    retraso = llegada - entrada
    if retraso <= tolerancia:
        return 0
    return retraso
print(minutos_tarde("08:00", "08:17"))
