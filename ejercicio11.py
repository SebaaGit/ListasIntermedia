# Desafío Final: Control de una bodega
# despachos = [120, 95, 150, 80, 110, 130, 105]
# Desarrolle un programa que realice todas las siguientes operaciones:
# 1. Agregar dos nuevos despachos.
# 2. Eliminar el menor y el mayor valor registrados.
# 3. Mostrar la cantidad de días registrados.
# 4. Calcular el total de cajas despachadas.
# 5. Mostrar el promedio de cajas despachadas (usar sum() y len()).
# 6. Mostrar una copia ordenada de la lista sin modificar la original.
# 7. Ordenar finalmente la lista original y mostrarla.

despachos = [120, 95, 150, 80, 110, 130, 105]

# 1. Agregar dos nuevos despachos.
for t in range(2):
    nuevos_despachos = int(input("Ingrese nuevo despacho: "))
    despachos.append(nuevos_despachos)
print(despachos)
# 2. Eliminar el menor y el mayor valor registrados.
print("")
print("Valor a eliminar:", min(despachos))
despachos.remove(min(despachos))
print("Valor a eliminar:", max(despachos))
despachos.remove(max(despachos))
# 3. Mostrar la cantidad de días registrados.
print("")
cantidad_dias_registrados = len(despachos)
print("Cantidad de dias registrados:", cantidad_dias_registrados)
print("")
# 4. Calcular el total de cajas despachadas
total_cajas_despachadas = sum(despachos)
print("Total de cajas:", total_cajas_despachadas)
print("")
# 5. Mostrar el promedio de cajas despachadas (usar sum() y len()).
promedio_cajas_despachadas = sum(despachos) / len(despachos)
print("Promedio de cajas despachadas:", promedio_cajas_despachadas)
print("")
# 6. Mostrar una copia ordenada de la lista sin modificar la original.
copia_lista = sorted(despachos)
copia_lista.sort
print("Copia lista ordenada:", copia_lista)
print("")
despachos.sort()
print("Lista original ordenada:")
print(despachos)


