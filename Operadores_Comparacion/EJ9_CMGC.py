# Ejercicio 9
# CMGC


nombre_estudiante = " Carmen Grajeda "
promedio = 78
matricula_pagada = True
activo = True

# Datos institucionales
estidiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante            # misma referencia
alumnos_autorizados = [ "Carmen Grajeda", "Carlos Mendez", "Ana Ruiz"]

# Validaciones
promedio_valido = promedio >= 75                          # Comparacion
estado_valido = matricula_pagada and activo               # Logicos
mismo_registro = estidiante_registrado is registro_oficial       # Identidad
autorizado =  nombre_estudiante in alumnos_autorizados           # Pertenencia

# Resultados
print()
print( " Promedio valido: ", promedio_valido)
print( " Estado de cuenta y activo: ", estado_valido)
print( " ¿Es el mismo registro oficial?", mismo_registro)
print( " ¿Esta en la lista de autorizados? ", autorizado)

# Validacion final combinada
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print( " ¿Puede presentar el examen final? ", puede_presentar_examen)



