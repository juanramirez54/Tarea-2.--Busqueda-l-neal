def busqueda_lineal(lista, objetivo):
    """
    Implementa la búsqueda lineal en una lista de elementos.

    Parámetros:
        lista (list): Conjunto de valores.
        objetivo (int o float): Elemento a localizar.

    Retorna:
        int: Número de comparaciones realizadas.
    """
    comparaciones = 0
    for item in lista:
        comparaciones += 1
        if item == objetivo:
            return comparaciones
    return comparaciones


# Caso 1: El elemento está presente en la lista
valores = [10, 25, 30, 45, 50, 65, 80]
buscado = 45
comparaciones_1 = busqueda_lineal(valores, buscado)
print(f"Lista: {valores}")
print(f"Elemento a buscar: {buscado}")
print(f"Comparaciones hechas: {comparaciones_1}")
print("Resultado: El elemento sí está en la lista.")

print("\n" + "-"*35 + "\n")

# Caso 2: El elemento no está en la lista
valores_2 = [10, 25, 30, 45, 50, 65, 80]
buscado_2 = 90
comparaciones_2 = busqueda_lineal(valores_2, buscado_2)
print(f"Lista: {valores_2}")
print(f"Elemento a buscar: {buscado_2}")
print(f"Comparaciones hechas: {comparaciones_2}")
print("Resultado: El elemento no aparece en la lista.")

# Complejidad T(n)= 3n + 2
# Complejidad T(s)= 2       