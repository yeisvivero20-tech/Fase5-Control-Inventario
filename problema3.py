# Fase 5 - Fundamentos de Programacion
# Estudiante: Jose Nubier Guzman Monsalve
# Problema 3 - Control de inventario

inventario = [
    [101, "Cuadernos", 5, 15],
    [102, "Lapices", 20, 10],
    [103, "Borradores", 4, 12],
    [104, "Marcadores", 10, 10],
    [105, "Carpetas", 3, 15]
]

# Funcion para calcular la cantidad a pedir
def calcular_pedido(actual, minimo):
    if actual < minimo:
        return minimo - actual
    else:
        return 0

# Mostrar los resultados
print("CONTROL DE INVENTARIO")
print("---------------------------")

for articulo in inventario:
    nombre = articulo[1]
    actual = articulo[2]
    minimo = articulo[3]

    pedido = calcular_pedido(actual, minimo)

    print(nombre, "- Cantidad a pedir:", pedido)

print("---------------------------")
print("Fin del programa")