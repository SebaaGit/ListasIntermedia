# 7. Registro de gastos familiares
# gastos = [12000, 35000, 18000, 9000, 42000, 15000]
# a) Mostrar el gasto total.
# b) Eliminar el gasto más alto y el más bajo.
# c) Agregar un nuevo gasto.
# d) Mostrar la lista ordenada.

gastos = [12000, 35000, 18000, 9000, 42000, 15000]

# a) Mostrar el gasto total.
gasto_total = sum(gastos)
print("Gasto total:", gasto_total)
# b) Eliminar el gasto más alto y el más bajo.
print("Gasto menor a eliminar:", min(gastos))
gastos.remove(min(gastos))
print("Gasto maximo a eliminar:", max(gastos))
gastos.remove(max(gastos))
# c) Agregar un nuevo gasto.
nuevo_gasto = int(input("Ingrese nuevo valor: "))
gastos.append(nuevo_gasto)
# d) Mostrar la lista ordenada.
gastos.sort()
print("Lista ordenada:", gastos)
print("Total actualizado:", sum(gastos))

