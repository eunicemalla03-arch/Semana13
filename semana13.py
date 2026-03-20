# Definimos la función con parámetros y retorno
def calcular_promedio(nota1, nota2, nota3):
    promedio = (nota1 + nota2 + nota3) / 3
    return promedio  # Retorna el resultado

# Llamada a la función con valores de ejemplo
resultado = calcular_promedio(18, 15, 20)

# Mostrar el resultado en pantalla
print("El promedio de las tres notas es:", resultado)