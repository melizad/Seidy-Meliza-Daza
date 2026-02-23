cantidadNotas = 5
calificacionAcumulada = 0
i = 0
while i < cantidadNotas:
    calificacionAcumulada += int(input('Ingrese su calificacion: '))
    i += 1
promedio = calificacionAcumulada/cantidadNotas
if promedio >=60:
    print('Aprobado')
elif promedio >=40 and promedio <=59:
    print('En recuperación')
else:
    print('Reprobado')
    