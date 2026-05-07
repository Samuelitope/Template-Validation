import datetime
from tabulate import tabulate
import re

# Conjunto de días de la semana válidos
dias_validos = {"Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"}

# Definir las listas de materias para cada semestre
semestre_1_materias = [
    "Calculo diferencial",
    "Catedra Faria",
    "Contabilidad I",
    "Habilidades comunicativas",
    "Teoria general de la administracion",
    "Teoria general de sistemas"
]

semestre_2_materias = [
    "Administracion publica",
    "Electrica sociohumanistica I",
    "Estadistica I",
    "Legislacion comercial",
    "Macroecnomia I",
    "Tecnica financieras"
]

semestre_3_materias = [
    "Administracion publica",
    "Electrica sociohumanistica I",
    "Estadistica I",
    "Legislacion comercial",
    "Macroecnomia I",
    "Tecnica financieras"
]

semestre_4_materias = [
    "Economia Colombiana",
    "Electrica Sociohumanistica II",
    "Estadistica II",
    "Fundamentos de mercadeo",
    "Historia Empesarial Colombiana",
    "Legislacion laboral"
]

semestre_5_materias = [
    "Administradicion de base de datos I",
    "Analisis financiero I",
    "Economia solidaria",
    "Etica",
    "Legislacion tributaria",
    "Modelo gerenciales"
]

semestre_6_materias = [
    "Analisis financiero II",
    "Comportamiento organizacional",
    "Educacion ambiental",
    "Electiva profesional I",
    "Investigacion de mercados",
    "Investigacion de operaciones"
]

semestre_7_materias = [
    "Administracion de produccion",
    "Analisis y diseno de sistemas de informacion",
    "Comportamiento del consumidor",
    "Desarrollo empresarial",
    "Electrica empresarial",
    "Electrica profesional II",
    "Gerencia del talento humano"
]

semestre_8_materias = [
    "Electrica profesional III",
    "Gerencia de MIPYMES",
    "Gerencia estrategica",
    "Gestion de proyectos",
    "Gestion del conocimientos",
    "Habilidades Gerenciales"
]

semestre_9_materias = [
    "Comercio electronico",
    "Consultorio Empresarial",
    "Gerencia de mercados",
    "Gestion de calidad",
    "Laboratorio de simulacion gerencial",
    "Prospectiva"
]

semestre_10_materias = [
    "ACTIV DEPOR, RECRE Y CULTU-DEP UNIVERSITARIO",
    "Civica y constitucion",
    "Informatica Basica",
    "Trabajo de grado"
]


# Base de datos de usuarios (estudiantes, profesores y administrador)
base_de_datos = {
    'profesor1': {
        'nombre': 'Profesor1',
        'apellido': '1',
        'numero_documento': '111111111',
        'tipo_documento': 'C.C',  # Abreviatura para cédula
        'tipo_usuario': 'profesor',
        'tipo_profesor': 'Cátedra',
        'contrasena': 'Contrasena2!'
    },
    'profesor2': {
        'nombre': 'Profesor2',
        'apellido': '2',
        'numero_documento': '12345',
        'tipo_documento': 'C.C',  # Abreviatura para cédula
        'tipo_usuario': 'profesor',
        'tipo_profesor': 'planta',
        'contrasena': 'Contrasena1'
    },
    'estudiante1': {
        'nombre': 'David',
        'apellido': '1',
        'numero_documento': '222222222',
        'tipo_documento': 'C.C',  # Abreviatura para cédula
        'tipo_usuario': 'estudiante',
        'contrasena': 'password',
        'programa': 'Administración de Empresas'
    },
    'estudiante2': {
        'nombre': 'Estudiante2',
        'apellido': '2',
        'numero_documento': '1234',
        'tipo_documento': 'C.C',  # Abreviatura para cédula
        'tipo_usuario': 'estudiante',
        'contrasena': 'Contrasena2',
        'programa': 'Administración de Empresas'
    },
    'admin': {
        'nombre': 'Administrador',
        'apellido': '',
        'numero_documento': '555555555',
        'tipo_documento': 'C.C',  # Abreviatura para cédula
        'tipo_usuario': 'administrador',
        'contrasena': '123'
    }
}

# Función para obtener el tipo de documento de un usuario
def obtener_tipo_documento(usuario):
    if usuario in base_de_datos:
        tipo_documento = base_de_datos[usuario].get('tipo_documento', 'Desconocido')
        numero_documento = base_de_datos[usuario].get('numero_documento', 'Desconocido')
        return f'{tipo_documento} {numero_documento}'
    else:
        return 'Desconocido'

# Modifica la base de datos de listas de asistencia para incluir el campo "profesor"
listas_asistencia = {}

# Función para verificar si un profesor tiene una materia y grupo en su horario
def verificar_horario_profesor(profesor, materia, grupo):
    if profesor in base_de_datos and 'horario' in base_de_datos[profesor]:
        horario_profesor = base_de_datos[profesor]['horario']
        if horario_profesor:
            for dia, materias in horario_profesor.items():
                for materia_horario in materias:
                    if materia_horario['materia'] == materia and materia_horario['grupo'] == grupo:
                        return True
    return False


def crear_lista_asistencia(profesor):
    materia = input("Ingresa el nombre de la materia: ")
    grupo = input("Ingresa el grupo de la materia: ")

    # Verificar si el profesor tiene esa materia y grupo en su horario
    if verificar_horario_profesor(profesor, materia, grupo):
        # Solicitar al profesor que ingrese la fecha manualmente
        while True:
            fecha_str = input("Ingresa la fecha DD/MM/AAAA: ")
            try:
                dia, mes, anio = map(int, fecha_str.split('/'))
                fecha_ingresada = datetime.datetime(anio, mes, dia)
                fecha_limite = datetime.datetime(2023, 12, 31)

                if fecha_ingresada <= fecha_limite:
                    break
                else:
                    print("La fecha no puede ser posterior a 2023. Inténtalo de nuevo.")
            except ValueError:
                print("Formato de fecha incorrecto. Ingresa la fecha en formato DD/MM/AAAA.")

        # Verificar si ya existe una lista con los mismos atributos
        clave_lista_existente = f"{materia} - {grupo} - {fecha_str}"
        if clave_lista_existente in listas_asistencia:
            print("Ya existe una lista de asistencia con la misma materia, grupo y fecha. No se puede crear otra.")
            return

        lista_asistencia = []

        while True:
            nombre_estudiante = input("\nIngresa el nombre del estudiante: ")
            apellido_estudiante = input("Ingresa el apellido del estudiante: ")
            documento_estudiante = input("Ingresa el número de documento del estudiante: ")
            programa_estudiante = input("Ingresa el programa que cursa el estudiante: ")

            # Verificar si el número de documento del estudiante existe en la base de datos y tiene información completa
            estudiante_en_base_de_datos = False
            for usuario, datos_estudiante in base_de_datos.items():
                if usuario.startswith('estudiante') and datos_estudiante['numero_documento'] == documento_estudiante and datos_estudiante['programa'] == programa_estudiante:
                    estudiante_en_base_de_datos = True
                    break

            if estudiante_en_base_de_datos:
                # Verificar si el estudiante ya está en la lista de asistencia
                estudiante_ya_presente = False
                for estudiante in lista_asistencia:
                    if estudiante['documento_estudiante'] == documento_estudiante:
                        estudiante_ya_presente = True
                        break

                if not estudiante_ya_presente:
                    lista_asistencia.append({
                        'nombre_estudiante': nombre_estudiante,
                        'apellido_estudiante': apellido_estudiante,
                        'documento_estudiante': documento_estudiante,
                        'programa_estudiante': programa_estudiante
                    })
                else:
                    print("El estudiante ya está presente en la lista.")
            else:
                print("El estudiante no se encuentra en la base de datos o no tiene información completa.")

            otro_estudiante = input("\n¿Deseas agregar otro estudiante a la lista? (Sí/No): ").lower()
            if otro_estudiante != 'si':
                break

        if lista_asistencia:
            clave_lista = f"{materia} - {grupo} - {fecha_str}"
            listas_asistencia[clave_lista] = {
                'profesor': profesor,
                'fecha': fecha_str,
                'materia': materia,
                'grupo': grupo,
                'asistentes': lista_asistencia
            }

            print(f"Lista de asistencia creada exitosamente para la materia '{materia}', grupo '{grupo}'.")
        else:
            print("No se creó la lista de asistencia ya que no se agregaron estudiantes válidos.")
    else:
        print("No tienes permitido crear una lista de asistencia para esta materia y grupo en tu horario.")



def imprimir_lista_asistencia(lista):
    print("Lista de Asistencia:")
    print(f"Fecha: {lista['fecha']}")
    print(f"Materia: {lista['materia']}")
    print(f"Grupo: {lista['grupo']}")

    headers = ["Nombre", "Documento", "Programa"]
    table_data = []

    for estudiante in lista['asistentes']:
        table_data.append([f"{estudiante['nombre_estudiante']} {estudiante['apellido_estudiante']}",
                           estudiante['documento_estudiante'],
                           estudiante['programa_estudiante']])

    # Imprimir la tabla utilizando tabulate
    print(tabulate(table_data, headers, tablefmt="grid"))

def contar_asistencias(estudiante_documento, materia, profesor, grupo):
    contador = 0
    for clave_lista, lista in listas_asistencia.items():
        if lista['materia'] == materia and lista['profesor'] == profesor and lista['grupo'] == grupo:
            for estudiante in lista['asistentes']:
                if estudiante['documento_estudiante'] == estudiante_documento:
                    contador += 1
                    break  # Salir del bucle una vez que se encuentra una asistencia del estudiante
    if contador == 0:
        return -1  # Retornar -1 si no se encontraron asistencias del estudiante en la lista del profesor
    return contador


def ingresar_nota(usuario):
    materia = input("Ingresa el nombre de la materia: ")
    grupo = input("Ingresa el grupo de la materia: ")  # Agregamos esta línea para solicitar el grupo

    # Verificar si la materia y el grupo existen en alguna lista
    lista_encontrada = False
    for clave_lista, lista in listas_asistencia.items():
        if lista['materia'] == materia and lista['profesor'] == usuario and lista['grupo'] == grupo:
            lista_encontrada = True
            break

    if not lista_encontrada:
        print("La materia o el grupo no existen en ninguna lista de asistencia o no tienes permiso para acceder a ellos.")
        return

    numero_documento_estudiante = input("\nIngresa el número de documento del estudiante: ")

    # Verificar si el número de documento del estudiante existe en las listas de asistencia
    estudiante_encontrado = False
    for clave_lista, lista in listas_asistencia.items():
        if lista['materia'] == materia and lista['profesor'] == usuario and lista['grupo'] == grupo:
            for estudiante in lista['asistentes']:
                if estudiante['documento_estudiante'] == numero_documento_estudiante:
                    estudiante_encontrado = True
                    break
            if estudiante_encontrado:
                break

    if estudiante_encontrado:
        while True:
            nota_estudiante = input("Ingresa la nota del estudiante (entre 0.1 y 5.0, utiliza solo puntos o comas como separadores): ")

            # Verificar si la nota cumple con las condiciones requeridas
            if re.match(r"^[0-5]?(\.[0-9]+)?([,][0-9]+)?$", nota_estudiante):
                nota_estudiante = nota_estudiante.replace(',', '.')  # Reemplaza la coma por punto si es necesario
                nota_estudiante = float(nota_estudiante)

                if 0.1 <= nota_estudiante <= 5.0:
                    for clave_lista, lista in listas_asistencia.items():
                        if lista['materia'] == materia and lista['profesor'] == usuario and lista['grupo'] == grupo:
                            for estudiante in lista['asistentes']:
                                if estudiante['documento_estudiante'] == numero_documento_estudiante:
                                    estudiante['nota'] = nota_estudiante
                                    print(f"Nota ingresada exitosamente para el estudiante con número de documento {numero_documento_estudiante} en la materia {materia}, grupo {grupo}.")
                                    return
                else:
                    print("La nota debe estar en el rango de 0.1 a 5.0.")
            else:
                print("Formato de nota incorrecto. Ingresa una nota válida (entre 0.1 y 5.0, solo puntos o comas como separadores).")
    else:
        print("El estudiante no se encuentra en la lista de asistencia para esta materia y grupo o no tienes permiso para acceder a ellos.")

def cambiar_contrasena(usuario):
    while True:
        contrasena_anterior = input("Ingresa tu contraseña actual: ")

        # Verificar si la contraseña anterior coincide con la almacenada en la base de datos
        if contrasena_anterior == base_de_datos[usuario]['contrasena']:
            while True:
                nueva_contrasena = input("Ingresa tu nueva contraseña: ")

                # Verificar si la nueva contraseña cumple con todas las reglas
                tiene_mayuscula = re.search(r'[A-Z]', nueva_contrasena)
                tiene_minuscula = re.search(r'[a-z]', nueva_contrasena)
                tiene_numeros = re.findall(r'[0-9]', nueva_contrasena)
                tiene_simbolo = re.search(r'[!@#$%^&*()_+{}\[\]:;<>,.?~\\/-]', nueva_contrasena)

                # Verificar si se cumplen todas las reglas
                if (
                    tiene_mayuscula and
                    tiene_minuscula and
                    len(tiene_numeros) >= 2 and
                    tiene_simbolo
                ):
                    # Cambiar la contraseña
                    base_de_datos[usuario]['contrasena'] = nueva_contrasena
                    print("Contraseña cambiada exitosamente.")
                    return
                else:
                    print("La contraseña no cumple con las reglas requeridas.")
                    volver_a_intentarlo = input("¿Deseas volver a intentarlo? (Sí/No): ").lower()
                    if volver_a_intentarlo != 'si':
                        break  # Salir del bucle para ingresar la nueva contraseña
        else:
            print("La contraseña anterior es incorrecta. Por favor, inténtalo de nuevo.")
            volver_a_intentarlo = input("¿Deseas volver a intentarlo? (Sí/No): ").lower()
            if volver_a_intentarlo != 'si':
                break  # Salir del bucle para ingresar la contraseña anterior

def ver_notas_estudiante(usuario):
    estudiante = base_de_datos[usuario]
    
    # Crear una lista de filas para la tabla de notas
    notas_table = []

    for lista in listas_asistencia.values():
        for asistente in lista['asistentes']:
            if asistente['documento_estudiante'] == estudiante['numero_documento']:
                if 'nota' in asistente:
                    materia = lista['materia']  # Obtener la materia
                    grupo = lista['grupo']  # Obtener el grupo
                    nota = asistente['nota']  # Obtener la nota
                    notas_table.append([materia, grupo, nota])
                else:
                    notas_table.append(["No disponible", "No disponible", "No disponible"])

            # Imprimir la tabla utilizando tabulate
            print("\nNotas del Estudiante:")
            headers = ["Materia", "Grupo", "Nota"]
            print(tabulate(notas_table, headers, tablefmt="grid"))

    if not notas_table:
        print("No hay notas disponibles para este estudiante.")


def panel_estudiante(usuario):
    while True:
        print("\nSelecciona una opción:")
        print("1. Ver notas")
        print("2. Cambiar contraseña")
        print("3. Ver mi horario")
        print("4. Salir")

        opcion = input("Ingresa el número de la opción que deseas: ")

        if opcion == '1':
            ver_notas_estudiante(usuario)
        elif opcion == '2':
            cambiar_contrasena(usuario)  # Llama a la función para cambiar la contraseña
        elif opcion == '3':
            nombre_estudiante = base_de_datos[usuario]['nombre']
            ver_horario_estudiante(nombre_estudiante)  # Llama a la función para ver el horario del estudiante
        elif opcion == '4':
            print("Saliendo...")
            break  # Salir del panel y regresar a la pantalla de inicio de sesión
        else:
            print("Opción no válida. Por favor, selecciona una opción válida.")


def ver_horario_estudiante(nombre_estudiante):
    # Verificar si el estudiante existe en la base de datos
    estudiante_encontrado = None
    for usuario, datos_estudiante in base_de_datos.items():
        if usuario.startswith('estudiante') and datos_estudiante['nombre'] == nombre_estudiante:
            estudiante_encontrado = usuario
            break

    if estudiante_encontrado:
        # Verificar si el estudiante tiene un horario asignado
        if 'horario' in base_de_datos[estudiante_encontrado]:
            horario = base_de_datos[estudiante_encontrado]['horario']

            # Imprimir el horario agrupado por día en forma de tabla
            print(f"\nHorario asignado al estudiante {nombre_estudiante}:")

            for dia, detalles in horario.items():
                print(f"\nDía de la semana: {dia}")
                table_data = []

                for horario_item in detalles:
                    table_data.append([
                        horario_item['materia'],
                        horario_item['grupo'],
                        f"{horario_item['hora_inicio']} - {horario_item['hora_fin']}",
                        horario_item['aula']
                    ])

                headers = ["Materia", "Grupo", "Horario", "Aula"]
                print(tabulate(table_data, headers, tablefmt="grid"))
        else:
            print(f"El estudiante {nombre_estudiante} no tiene un horario asignado.")
    else:
        print("El estudiante no se encuentra en la base de datos.")
            

def panel_profesor(usuario):
    while True:
        print("\nSelecciona una opción:")
        print("1. Crear lista de asistencia")
        print("2. Imprimir lista de asistencia por nombre, grupo y fecha")
        print("3. Ver asistencias de un estudiante en una materia")
        print("4. Ingresar nota de un estudiante")
        print("5. Cambiar contraseña")
        print("6. Ver mi horario")
        print("7. Salir")

        opcion = input("Ingresa el número de la opción que deseas: ")

        if opcion == '1':
            crear_lista_asistencia(usuario)  # Llama a la función para crear una nueva lista de asistencia
        elif opcion == '2':
            if listas_asistencia:
                print("\nListas de Asistencia Disponibles:")
                for clave_lista, lista in listas_asistencia.items():
                    if lista['profesor'] == usuario:  # Solo muestra las listas del profesor actual
                        print(clave_lista)
                seleccion_lista = input("Ingresa el nombre de la lista de asistencia que deseas imprimir (nombre - grupo - fecha): ")
                if seleccion_lista in listas_asistencia and listas_asistencia[seleccion_lista]['profesor'] == usuario:
                    imprimir_lista_asistencia(listas_asistencia[seleccion_lista])
                else:
                    print("Lista de asistencia no encontrada o no tienes permitido acceder a ella.")
            else:
                print("No hay listas de asistencia disponibles.")
        elif opcion == '3':
            numero_documento_estudiante = input("Ingresa el número de documento del estudiante: ")
            materia = input("Ingresa el nombre de la materia: ")
            grupo = input("Ingresa el grupo de la materia: ")
            
            # Verificar si el número de documento del estudiante existe en la base de datos
            if numero_documento_estudiante in [datos_estudiante['numero_documento'] for usuario, datos_estudiante in base_de_datos.items() if usuario.startswith('estudiante')]:
                asistencias = contar_asistencias(numero_documento_estudiante, materia, usuario, grupo)  # Pasa el profesor como argumento
                if asistencias != -1:
                    print(f"El estudiante con número de documento {numero_documento_estudiante} asistió {asistencias} veces a la materia {materia}.")
                else:
                    print("No tienes permitido acceder a las asistencias de este estudiante o no se encontraron asistencias.")
            else:
                print("El estudiante no se encuentra en la base de datos o no es un estudiante válido.")
        elif opcion == '4':
            ingresar_nota(usuario)  # Llama a la función para ingresar la nota
        elif opcion == '5':
            cambiar_contrasena(usuario)  # Llama a la función para cambiar la contraseña
        elif opcion == '6':
             ver_horario_profesor(base_de_datos[usuario]['nombre'])
        elif opcion == '7':
            print("Saliendo...")
            break  # Salir del panel y regresar a la pantalla de inicio de sesión
        else:
            print("Opción no válida. Por favor, selecciona una opción válida.")


# Función para asignar horarios automáticamente para estudiantes en el primer semestre
def asignar_horarios_auto(usuario):
    # Verifica que el usuario sea un estudiante y esté en el primer semestre
    if usuario['tipo_usuario'] == 'estudiante' and usuario.get('semestre') == 'Semestre 1':
        usuario['horario'] = {
            'Lunes': [
                {
                    'materia': 'Calculo Diferencial',
                    'grupo': 'AR',
                    'Créditos': '4',
                    'hora_inicio': '08:00 AM',
                    'hora_fin': '10:00 AM',
                    'aula': 'VR 101'
                    
                },
                {
                    'materia': 'Cátedra Faría',
                    'grupo': 'BR',
                    'Créditos': '2',
                    'hora_inicio': '10:00 AM',
                    'hora_fin': '11:00 AM',
                    'aula': 'GM 102',
                },
                {
                    'materia': 'Contabilidad I',
                    'grupo': 'GR',
                    'Créditos': '4',
                    'hora_inicio': '12:00 AM',
                    'hora_fin': '02:00 PM',
                    'aula': 'PT 205',
                },
            ],
            'Martes': [
                {
                    'materia': 'Habilidades Comunicativas',
                    'grupo': 'GR',
                    'Créditos': '4',
                    'hora_inicio': '08:00 AM',
                    'hora_fin': '09:30 AM',
                    'aula': 'VR 101',
                },
                {
                    'materia': 'Contabilidad I',
                    'grupo': 'BR',
                    'Créditos': '4',
                    'hora_inicio': '11:30 AM',
                    'hora_fin': '01:30 PM',
                    'aula': 'PT 202',
                },
                {
                    'materia': 'Teoría general de la administración',
                    'grupo': 'AR',
                    'hora_inicio': '01:30 PM',
                    'hora_fin': '02:30 PM',
                    'aula': 'PT 205',
                },
            ],
            # Agrega horarios para otros días de la semana
        }
        print("Horarios asignados automáticamente para el estudiante en el primer semestre.")

def crear_usuario():
    nuevo_nombre = input("Ingresa el nombre del nuevo usuario: ")
    nuevo_apellido = input("Ingresa el apellido del nuevo usuario: ")
    nuevo_numero_documento = input("Ingresa el número de documento del nuevo usuario: ")
    
    # Verificar si el número de documento ya existe en la base de datos
    if any(usuario_datos['numero_documento'] == nuevo_numero_documento for usuario_datos in base_de_datos.values()):
        print("El número de documento ya existe en la base de datos. No se puede crear otro usuario con el mismo número de documento.")
        return

    # Solicitar el tipo de documento y asegurarse de que sea 'C.C' o 'T.I'
    while True:
        tipo_documento = input("Ingresa el tipo de documento (C.C/T.I): ").upper().strip()
        if tipo_documento in ('C.C', 'T.I'):
            break
        else:
            print("Tipo de documento no válido. Debe ser 'C.C' o 'T.I'.")

    # Solicitar el tipo de usuario
    nuevo_tipo_usuario = input("Ingresa el tipo de usuario (administrador/profesor/estudiante): ").lower().strip()
    
    if nuevo_tipo_usuario == 'profesor':
        # Solicitar el tipo de profesor (cátedra, planta o tiempo completo ocasional)
        tipo_profesor = input("Ingresa el tipo de profesor (cátedra/planta/tiempo completo ocasional): ").lower()
        nueva_contrasena = input("Ingresa la contraseña para el nuevo profesor: ")

        nuevo_usuario = f'profesor{len([usuario for usuario in base_de_datos if usuario.startswith("profesor")]) + 1}'  # Genera un nombre de usuario único
        base_de_datos[nuevo_usuario] = {
            'nombre': nuevo_nombre,
            'apellido': nuevo_apellido,
            'numero_documento': nuevo_numero_documento,
            'tipo_usuario': nuevo_tipo_usuario,
            'tipo_documento': tipo_documento,  # Agrega el tipo de documento
            'contrasena': nueva_contrasena,  # Asigna la contraseña ingresada
            'tipo_profesor': tipo_profesor  # Agrega el tipo de profesor
        }
        print(f"Nuevo usuario '{nuevo_usuario}' creado exitosamente como profesor de tipo '{tipo_profesor}'.")
    else:
        if nuevo_tipo_usuario == 'estudiante':
            nuevo_programa = input("Ingresa el programa al que pertenece el nuevo estudiante: ")
            nueva_contrasena = input("Ingresa la contraseña para el nuevo estudiante: ")

             # Asigna el semestre automáticamente como "Semestre 1"
            semestre = "Semestre 1"

            nuevo_usuario = f'estudiante{len([usuario for usuario in base_de_datos if usuario.startswith("estudiante")]) + 1}'  # Genera un nombre de usuario único
            base_de_datos[nuevo_usuario] = {
                'nombre': nuevo_nombre,
                'apellido': nuevo_apellido,
                'numero_documento': nuevo_numero_documento,
                'tipo_usuario': nuevo_tipo_usuario,
                'tipo_documento': tipo_documento,  # Agrega el tipo de documento
                'contrasena': nueva_contrasena,  # Asigna la contraseña ingresada
                'programa': nuevo_programa,
                'semestre': semestre  # Asigna el semestre automáticamente
            }
            print(f"Nuevo usuario '{nuevo_usuario}' creado exitosamente como estudiante.")

             # Llama a la función para asignar horarios automáticamente
            asignar_horarios_auto(base_de_datos[nuevo_usuario])

        else:
            print("Tipo de usuario no válido. Debes seleccionar 'profesor' o 'estudiante'.")


def asignar_horario_estudiante():
    # Solicitar al administrador que ingrese el nombre del estudiante al que desea asignar un horario
    nombre_estudiante = input("Ingresa el nombre del estudiante al que deseas asignar un horario: ")

    # Verificar si el estudiante existe en la base de datos
    estudiante_encontrado = None
    for usuario, datos_estudiante in base_de_datos.items():
        if usuario.startswith('estudiante') and datos_estudiante['nombre'] == nombre_estudiante:
            estudiante_encontrado = usuario
            break

    if estudiante_encontrado:
        # Mostrar los horarios disponibles de todos los profesores automáticamente
        print("Horarios disponibles de todos los profesores:")
        materia_asignada = False  # Variable de bandera

        for usuario, datos_profesor in base_de_datos.items():
            if usuario.startswith('profesor') and 'horario' in datos_profesor:
                nombre_profesor = datos_profesor['nombre']
                horario_profesor = datos_profesor['horario']

                # Iterar sobre los días de la semana en el horario del profesor
                for dia_semana in horario_profesor:
                    # Mostrar el día de la semana y las materias disponibles en forma de tabla
                    print(f"\nMaterias disponibles para el {dia_semana} con el profesor {nombre_profesor}:")
                    detalles_materias = []
                    for detalle in horario_profesor[dia_semana]:
                        materia = detalle['materia']
                        grupo = detalle['grupo']
                        hora_inicio = detalle['hora_inicio']
                        hora_fin = detalle['hora_fin']
                        aula = detalle['aula']
                        detalles_materias.append([materia, grupo, hora_inicio, hora_fin, aula])

                    # Imprimir la tabla de materias disponibles
                    print(tabulate(detalles_materias, headers=['Materia', 'Grupo', 'Hora de inicio', 'Hora de fin', 'Aula'], tablefmt='grid'))

                    # Solicitar al administrador que elija una materia
                    materia_elegida = input("Elige una materia de la lista: ")

                    # Verificar si la materia elegida está en la lista de materias disponibles
                    if any(row[0] == materia_elegida for row in detalles_materias):
                        # Encontrar los detalles de la materia seleccionada
                        materia_seleccionada = None
                        for detalle in horario_profesor[dia_semana]:
                            if detalle['materia'] == materia_elegida:
                                materia_seleccionada = detalle
                                break

                        # Asignar la materia seleccionada al estudiante
                        if 'horario' not in base_de_datos[estudiante_encontrado]:
                            base_de_datos[estudiante_encontrado]['horario'] = {}

                        base_de_datos[estudiante_encontrado]['horario'].update({dia_semana: [materia_seleccionada]})

                        print(f"\nMateria asignada correctamente al estudiante {nombre_estudiante}.")
                        materia_asignada = True  # Actualiza la variable de bandera
                        break  # Salir del bucle una vez que se haya asignado una materia

        if not materia_asignada:
            print(f"No hay horario disponible para el estudiante {nombre_estudiante}.")
    else:
        print(f"El estudiante {nombre_estudiante} no existe en la base de datos.")


def asignar_horario():
    # Solicitar al administrador que ingrese el nombre del profesor al que desea asignar un horario
    nombre_profesor = input("Ingresa el nombre del profesor al que deseas asignar un horario: ")

    # Verificar si el profesor existe en la base de datos
    profesor_encontrado = None
    for usuario, datos_profesor in base_de_datos.items():
        if usuario.startswith('profesor') and datos_profesor['nombre'] == nombre_profesor:
            profesor_encontrado = usuario
            break

    if profesor_encontrado:
        # Crear una estructura para almacenar la información del horario
        horario = {}
        hora_inicio_obj = None  # Definir hora_inicio_obj fuera del bucle
        hora_fin_obj = None  # Definir hora_fin_obj fuera del bucle

        while True:
            # Solicitar el día de la semana y validar
            while True:
                dia_semana = input("Día de la semana: ").capitalize()

                if dia_semana in dias_validos:
                    break
                else:
                    print("Día no válido. Debes ingresar un día de la semana válido.")

            # Solicitar materia y verificar si está en la lista de materias
            while True:
                materia = input("Materia: ")
                if materia in semestre_1_materias or materia in semestre_2_materias or materia in semestre_3_materias or materia in semestre_4_materias or materia in semestre_5_materias or materia in semestre_6_materias or materia in semestre_7_materias or materia in semestre_8_materias or materia in semestre_9_materias or materia in semestre_10_materias:
                    break
                else:
                    print("La materia no está en la lista de materias válidas.")

            grupo = input("Grupo: ")

            # Solicitar hora de inicio en formato HH:MM AM/PM y validar dentro del rango de 6:00 AM a 6:00 PM
            while True:
                hora_inicio = input("Hora de inicio (HH:MM AM/PM): ")
                try:
                    hora_inicio_obj = datetime.datetime.strptime(hora_inicio, "%I:%M %p")
                    if hora_inicio_obj.time() < datetime.time(6, 0) or hora_inicio_obj.time() > datetime.time(18, 0):
                        print("La hora debe estar dentro del rango de 6:00 AM a 6:00 PM.")
                    else:
                        break
                except ValueError:
                    print("Formato de hora incorrecto. Ingresa la hora en formato HH:MM AM/PM.")

            # Solicitar hora de fin en formato HH:MM AM/PM y validar dentro del rango de 6:00 AM a 6:00 PM
            while True:
                hora_fin = input("Hora de fin (HH:MM AM/PM): ")
                try:
                    hora_fin_obj = datetime.datetime.strptime(hora_fin, "%I:%M %p")
                    if hora_fin_obj.time() < datetime.time(6, 0) or hora_fin_obj.time() > datetime.time(18, 0):
                        print("La hora debe estar dentro del rango de 6:00 AM a 6:00 PM.")
                    elif hora_inicio_obj >= hora_fin_obj:
                        print("La hora de fin debe ser posterior a la hora de inicio.")
                    else:
                        break
                except ValueError:
                    print("Formato de hora incorrecto. Ingresa la hora en formato HH:MM AM/PM.")

            aula = input("Aula: ")

            horario_item = {
                'materia': materia,
                'grupo': grupo,
                'hora_inicio': hora_inicio,
                'hora_fin': hora_fin,
                'hora_inicio_obj': hora_inicio_obj,
                'hora_fin_obj': hora_fin_obj,
                'aula': aula
            }

            # Agregar el horario del día a la estructura
            if dia_semana not in horario:
                horario[dia_semana] = []

            horario[dia_semana].append(horario_item)

            agregar_otro = input("¿Deseas agregar otro día, materia, grupo, hora inicio, hora fin y aula? (Sí/No): ").lower()
            if agregar_otro != 'si':
                break

        # Asignar el horario al profesor
        if 'horario' not in base_de_datos[profesor_encontrado]:
            base_de_datos[profesor_encontrado]['horario'] = {}

        base_de_datos[profesor_encontrado]['horario'].update(horario)

        imprimir_horario = input("¿Deseas imprimir el horario recién creado? (Sí/No): ")
        if imprimir_horario.lower() == 'si':
            # Imprimir el horario agrupado por día en forma de tabla
            print(f"\nHorario asignado al profesor {nombre_profesor}:")

            for dia, detalles in horario.items():
                print(f"\nDía de la semana: {dia}")
                table_data = []

                for horario_item in detalles:
                    table_data.append([
                        horario_item['materia'],
                        horario_item['grupo'],
                        f"{horario_item['hora_inicio']} - {horario_item['hora_fin']}",
                        horario_item['aula']
                    ])

                headers = ["Materia", "Grupo", "Horario", "Aula"]
                print(tabulate(table_data, headers, tablefmt="grid"))

            print(f"Horario asignado exitosamente al profesor {nombre_profesor}. Vuelve al panel de administrador.")
    else:
        print("El profesor no se encuentra en la base de datos.")

def tiene_horario_coincidente(base_de_datos, profesor_encontrado, dia_semana, materia, grupo, hora_inicio_obj, hora_fin_obj):
    if 'horario' not in base_de_datos[profesor_encontrado]:
        return False

    horario_profesor = base_de_datos[profesor_encontrado]['horario']

    if dia_semana in horario_profesor:
        for horario_item in horario_profesor[dia_semana]:
            if (
                horario_item['materia'] == materia and
                horario_item['grupo'] == grupo and
                horario_item['hora_inicio_obj'] == hora_inicio_obj and
                horario_item['hora_fin_obj'] == hora_fin_obj
            ):
                return True

    return False


def ver_horario_profesor(nombre_profesor):
    # Verificar si el profesor existe en la base de datos
    profesor_encontrado = None
    for usuario, datos_profesor in base_de_datos.items():
        if usuario.startswith('profesor') and datos_profesor['nombre'] == nombre_profesor:
            profesor_encontrado = usuario
            break

    if profesor_encontrado:
        # Verificar si el profesor tiene un horario asignado
        if 'horario' in base_de_datos[profesor_encontrado]:
            horario = base_de_datos[profesor_encontrado]['horario']

            # Imprimir el horario agrupado por día en forma de tabla
            print(f"\nHorario asignado al profesor {nombre_profesor}:")

            for dia, detalles in horario.items():
                print(f"\nDía de la semana: {dia}")
                table_data = []

                for horario_item in detalles:
                    table_data.append([
                        horario_item['materia'],
                        horario_item['grupo'],
                        f"{horario_item['hora_inicio']} - {horario_item['hora_fin']}",
                        horario_item['aula']
                    ])

                headers = ["Materia", "Grupo", "Horario", "Aula"]
                print(tabulate(table_data, headers, tablefmt="grid"))
        else:
            print(f"El profesor {nombre_profesor} no tiene un horario asignado.")
    else:
        print("El profesor no se encuentra en la base de datos.")




def panel_administrador():
    while True:
        print("\nSelecciona una opción:")
        print("1. Crear nuevo usuario")
        print("2. Asignar horario a un profesor")
        print("3. Asignar horario a un estudiante")
        print("4. Salir")

        opcion = input("Ingresa el número de la opción que deseas: ")

        if opcion == '1':
            crear_usuario()  # Llama a la función para crear un nuevo usuario
        elif opcion == '2':
            asignar_horario()
        elif opcion == '3':
            asignar_horario_estudiante()
        elif opcion == '4':
            print("Saliendo...")
            break  # Salir del panel y regresar a la pantalla de inicio de sesión
        else:
            print("Opción no válida. Por favor, selecciona una opción válida.")

def iniciar_sesion():
    while True:
        # Encabezado "Bienvenido a la Universidad de los Andes"
        print("=" * 50)
        print("Bienvenido a la Universidad de Pamplona".center(50))
        print("=" * 50)
        
        # Encabezado "Menú Principal" con líneas de separación
        print("\n=============== Menú Principal ===============".center(50))
        
        usuario = input('Usuario: ')
        contrasena = input('Contraseña: ')

        if usuario in base_de_datos and base_de_datos[usuario]['contrasena'] == contrasena:
            tipo_usuario = base_de_datos[usuario]['tipo_usuario']
            nombre_completo = f"{base_de_datos[usuario]['nombre']} {base_de_datos[usuario]['apellido']}"
            tipo_documento = obtener_tipo_documento(usuario)
            print(f'Bienvenido, {nombre_completo} ({tipo_usuario}). \nDocumento: {tipo_documento}')

            # Mostrar el programa y el número de documento para estudiantes
            if tipo_usuario == 'estudiante':
                print(f'Programa: {base_de_datos[usuario]["programa"]}')

            if tipo_usuario == 'profesor':
                panel_profesor(usuario)
            elif tipo_usuario == 'estudiante':
                panel_estudiante(usuario)
            elif tipo_usuario == 'administrador':
                panel_administrador()
        else:
            print('Nombre de usuario o contraseña incorrectos. Inténtalo de nuevo.')

        # Pregunta si desea volver a iniciar sesión
        reiniciar = input('¿Deseas volver a iniciar sesión? (Sí/No): ')
        if reiniciar.lower() != 'si':
            break  # Salir del bucle principal si no se desea reiniciar la sesión

if __name__ == "__main__":
    iniciar_sesion()
