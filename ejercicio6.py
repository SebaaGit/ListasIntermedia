# 6. Puntajes de un videojuego
# puntajes = [1500, 900, 2400, 1800, 1200, 2100]
# a) Eliminar el puntaje más bajo.
# b) Agregar un nuevo puntaje ingresado por teclado.
# c) Mostrar el mejor puntaje obtenido.
# d) Mostrar el ranking ordenado de mayor a menor.

puntajes = [1500, 900, 2400, 1800, 1200, 2100]

# a) Eliminar el puntaje más bajo.
puntajes.remove(min(puntajes))
# b) Agregar un nuevo puntaje ingresado por teclado.
nuevo_puntaje = int(input("Ingrese nuevo puntaje:"))
puntajes.append(nuevo_puntaje)
puntaje_maximo = max(puntajes)
print("Puntaje maximo", puntaje_maximo)
# d) Mostrar el ranking ordenado de mayor a menor.
print("Lista puntajes actualizada")
puntajes.sort()
print(puntajes)

