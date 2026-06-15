# 9. Campeonato escolar
# tiempos = [13.8, 14.1, 12.9, 13.4, 14.5, 13.1]
# a) Encontrar el mejor y el peor tiempo.
# b) Eliminar el peor tiempo.
# c) Mostrar los tiempos ordenados.
# d) Indicar cuántos competidores quedan registrados.


tiempos = [13.8, 14.1, 12.9, 13.4, 14.5, 13.1]

print(tiempos)
print("")
# a) Encontrar el mejor y el peor tiempo.
menor_tiempo = min(tiempos)
print("Menor tiempo:", menor_tiempo)
mejor_tiempo = max(tiempos)
print("")
print("Mejor tiempo:", mejor_tiempo)
# b) Eliminar el peor tiempo.
print("")
print("Tiempo a eliminar:", min(tiempos))
tiempos.remove(min(tiempos))
# c) Mostrar los tiempos ordenados.
print("")
tiempos.sort()
print("Lista ordenada:", tiempos)
# d) Indicar cuántos competidores quedan registrados.
print("")
cantidad_competidores = len(tiempos)
print("Cantidad de competidores",cantidad_competidores)




