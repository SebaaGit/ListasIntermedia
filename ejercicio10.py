# 10. Administración de un estacionamiento
# horas = [2, 5, 3, 8, 1, 4, 6]
# a) Agregar dos nuevos registros.
# b) Eliminar el vehículo que estuvo menos tiempo.
# c) Mostrar el total de horas acumuladas.
# d) Mostrar la lista ordenada.

horas = [2, 5, 3, 8, 1, 4, 6]

#Agregar 2 nuevos vehiculos
for t in range(2):
    ingresar_horas = int(input("Ingrese horas: "))
    horas.append(ingresar_horas)
#Eliminar el vehiculo que estuvo menos tiempo.
print("")
print("Tiempo a eliminar:", min(horas))
horas.remove(min(horas))
# c) Mostrar el total de horas acumuladas.
total_horas = sum(horas)
print("Total horas", total_horas)
# d) Mostrar la lista ordenada.
print("Lista ordenada")
horas.sort()
print(horas)


