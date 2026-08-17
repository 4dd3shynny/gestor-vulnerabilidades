# [ai-assisted]
# NOTA: Se utilizó asistencia de IA como apoyo durante el desarrollo del proyecto,
# principalmente para resolver dudas, revisar código, detectar errores y recibir
# orientación sobre algunas implementaciones. El diseño, integración, pruebas
# y comprensión del funcionamiento del programa son responsabilidad del autor.
#
# NOTA: Por autorización del profesor, se utiliza un diccionario
# para almacenar los datos de cada vulnerabilidad.
#main
import json

#operaciones de persistensia
def guardar_vulnerabilidades(vulnerabilidades):
    with open("datos/vulnerabilidades.json", "w") as archivo:
        json.dump(vulnerabilidades, archivo, indent=4)

# [ai-assisted]
def guardar_datos_txt(vulnerabilidades):
    with open("datos/datos.txt", "w") as archivo:
        for vulnerabilidad in vulnerabilidades:
            linea = "|".join([
                vulnerabilidad["codigo"],
                vulnerabilidad["descripcion"],
                vulnerabilidad["categoria"],
                str(vulnerabilidad["riesgo"]),
                vulnerabilidad["estado"]
            ])
            archivo.write(linea + "\n")

def guardar_datos(vulnerabilidades):
    guardar_vulnerabilidades(vulnerabilidades)
    guardar_datos_txt(vulnerabilidades)

# [ai-assisted]
def cargar_vulnerabilidades():
    vulnerabilidades = []
    try:
        with open("datos/datos.txt", "r") as archivo:
            for numero_linea, linea in enumerate(archivo, start=1):
                linea = linea.strip()

                if not linea:
                    continue

                campos = linea.split("|")

                if len(campos) != 5:
                    mostrar_error_linea(numero_linea)
                    continue

                codigo, descripcion, categoria, riesgo, estado = campos

                try:
                    riesgo = float(riesgo)
                except ValueError:
                    mostrar_error_riesgo_archivo(numero_linea)
                    continue

                vulnerabilidad = {
                    "codigo": codigo,
                    "descripcion": descripcion,
                    "categoria": categoria,
                    "riesgo": riesgo,
                    "estado": estado
                }

                vulnerabilidades.append(vulnerabilidad)

    except FileNotFoundError:
        return []

    return vulnerabilidades

#Funciones mostrar_*

def mostrar_main_menu():
    print('\n===== GESTOR DE VULNERABILIDADES =====')
    print('1. REGISTRAR VULNERABILIDAD')
    print('2. MOSTRAR VULNERABILIDADES')
    print('3. BUSCAR VULNERABILIDAD')
    print('4. MODIFICAR VULNERABILIDAD')
    print('5. ELIMINAR VULNERABILIDAD')
    print('6. ESTADISTICAS')
    print('7. SALIR')

def mostrar_categoria_menu():
    print('\nSELECCIONAR CATEGORIA:')
    print('1. RED')
    print('2. APLICACION')
    print('3. SISTEMA')
    print('0. Atras')

def mostrar_estado_menu():
    print('\nSELECCIONAR ESTADO:')
    print('1. ABIERTA')
    print('2. CERRADA')
    print('0. ATRAS')

def mostrar_buscar_menu():
    print('\nSELECCIONAR BUSQUEDA:')
    print('1. CODIGO')
    print('2. CATEGORIA')
    print('0. ATRAS')

def mostrar_detalle(vulnerabilidad):
    print ('----------------------------------\n')
    print (f'Codigo: {vulnerabilidad["codigo"]}')
    print (f'Descripcion: {vulnerabilidad["descripcion"]}')
    print (f'Categoria: {vulnerabilidad ["categoria"]}')
    print (f'Riesgo: {vulnerabilidad ["riesgo"]}')
    print (f'Estado: {vulnerabilidad ["estado"]}')
    print ('----------------------------------\n')

def mostrar_tabla(vulnerabilidades):
    print(
        f'{"#":<4}'
        f'{"CODIGO": <11}'
        f'{"DESCRIPCION": <20}'
        f'{"CATEGORIA": <15}'
        f'{"RIESGO": <11}'
        f'{"ESTADO": <11}'
    )
    print('-' * 72)
    for numero, vulnerabilidad in enumerate(vulnerabilidades, start= 1):
        print(f'{numero : <4}'
            f'{vulnerabilidad ["codigo"]:<11}'
            f'{vulnerabilidad ["descripcion"]: <20}'
            f'{vulnerabilidad ["categoria"]: <15}'
            f'{vulnerabilidad ["riesgo"]:<11}'
            f'{vulnerabilidad ["estado"]:<11}'
        )

def mostrar_resultado_categoria(resultado):
    if not resultado:
        print('No se encontraron vulnerabilidades')
        return

    mostrar_tabla(resultado)

def mostrar_resultado_codigo(resultado):
    if resultado is None:
        print('No se encontraron vulnerabilidades')
        return
    mostrar_detalle(resultado)

def mostrar_modificar_menu():
    print('\nSELECCIONAR CAMPO A MODIFICAR:')
    print('1. CODIGO')
    print('2. DESCRIPCION')
    print('3. CATEGORIA')
    print('4. RIESGO')
    print('5. ESTADO')
    print('0. ATRAS')

def mostrar_confirmacion_eliminar():
    print('\n¿DESEA ELIMINAR ESTA VULNERABILIDAD?')
    print('1. SI')
    print('0. NO')

def mostrar_estadisticas_titulo():
    print('\n===== ESTADISTICAS =====')

def mostrar_estadisticas(promedio,mayor,categorias):
    print(f'PROMEDIO DE RIESGO: {promedio:.2f}')
    print(f'RIESGO MAYOR: {mayor}')

    print('\n VULNERABILIDADES POR CATEGORIA:')
    print(f'RED: {categorias["RED"]}')
    print(f'APLICACION: {categorias["APLICACION"]}')
    print(f'SISTEMA: {categorias["SISTEMA"]}')


def mostrar_error_linea(numero_linea):
    print(f'Error en la linea {numero_linea}: cantidad de campos incorrecta.')

def mostrar_error_riesgo_archivo(numero_linea):
    print(f'Error en la linea {numero_linea}: riesgo no valido.')

def mostrar_error_rango(minimo, maximo):
    print (f'Opcion no valida. Debe introducir un numero entre {minimo} y {maximo}.')

def mostrar_error_entrada():
    print('Entrada no valida, Debe introducir un numero.')

def mostrar_error_vacio(campo):
    print(f'El {campo} no puede estar vacio.')

def mostrar_error_caracter(campo, caracter):
    print(f'El {campo} no puede contener el caracter {caracter}.')

def mostrar_error_riesgo(minimo, maximo):
    print(f'El riesgo debe estar entre {minimo} y {maximo}.')

def mostrar_error_codigo_existe():
    print('El codigo ya existe.')

def mostrar_no_encontrado():
    print('No se encontro la vulnerabilidad.')

def mostrar_lista_vacia():
    print('No hay vulnerabilidades registradas.')

def mostrar_cambio_exitoso(campo):
    print(f'Vulnerabilidad {campo} exitosamente.')

def mostrar_regla_no_aplica():
    print('No se encontraron vulnerabilidades que requieran atencion critica.')

def mostrar_resultado_regla(vulnerabilidad):
    mostrar_detalle(vulnerabilidad)
    print('ATENCION: ESTA VULNERABILIDAD REQUIERE ATENCION CRITICA.')


#funciones pedir_* 

def pedir_codigo():
    while True:
        codigo = input('Introduzca el codigo: ').strip()

        if codigo == '':
            mostrar_error_vacio("codigo")
            continue

        if '|' in codigo:
            mostrar_error_caracter("codigo","|")
            continue

        return codigo.upper()

def pedir_descripcion():
    while True:
        descripcion = input('Introduzca la descripcion: ').strip()

        if descripcion == '':
            mostrar_error_vacio("descripcion")
            continue

        if '|' in descripcion:
            mostrar_error_caracter("descripcion","|")
            continue
        return descripcion.upper()
    

def pedir_categoria():
    while True:
        try:
            mostrar_categoria_menu()
            opcion = int(input('Seleccione una opcion: '))

            if 0 <= opcion <= 3:
                match opcion:
                            case 1:
                                return 'RED'
                            case 2:
                                return 'APLICACION'
                            case 3:
                                return 'SISTEMA'
                            case 0:
                                return None
            mostrar_error_rango(0,3)
        except ValueError:
            mostrar_error_entrada()

def pedir_riesgo():
    while True:
        try:
            riesgo = float(input('Ingrese el riesgo: '))
        except ValueError: 
            mostrar_error_entrada()
            continue

        if riesgo >= 0.0 and riesgo <= 10.0:
            return riesgo
        mostrar_error_riesgo(0.0,10.0)

def pedir_estado():
    while True:
        try:
            mostrar_estado_menu()
            opcion = int(input('Seleccione una opcion: '))

            if 0 <= opcion <= 2:
                match opcion:
                            case 1:
                                return 'ABIERTA'
                            case 2:
                                return 'CERRADA'
                            case 0:
                                return None
            mostrar_error_rango(0,2)
        except ValueError:
            mostrar_error_entrada()

def pedir_opcion_menu():
        while True:
            try:
                mostrar_main_menu()
                opcion = int(input('Seleccione una opcion: '))

                if 1 <= opcion <= 7:
                    return opcion
                mostrar_error_rango(1,7)

            except ValueError:
                mostrar_error_entrada()

def pedir_opcion_busqueda():
    while True:
        try:
            mostrar_buscar_menu()
            busqueda = int(input('Seleccione una opcion: '))
            if 0 <= busqueda <= 2:
                return busqueda

            mostrar_error_rango(0,2)
        except ValueError:
            mostrar_error_entrada()

def pedir_opcion_modificar():
    while True:
        try: 
            mostrar_modificar_menu()
            modificar = int(input('Seleccione una opcion: '))
            if 0 <= modificar <= 5:
                return modificar

            mostrar_error_rango(0,5)
        except ValueError:
            mostrar_error_entrada()

def pedir_opcion_eliminar():
    while True:
        try:
            mostrar_confirmacion_eliminar()
            eliminar = int(input('Seleccione una opcion: '))
            if 0 <= eliminar <= 1:
                return eliminar
            mostrar_error_rango(0,1)
        except ValueError:
            mostrar_error_entrada()



#Funciones logicas 

def codigo_existe(codigo, vulnerabilidades):
    for vulnerabilidad in vulnerabilidades:
        if codigo == vulnerabilidad['codigo']:
            return True

    return False

def obtener_vulnerabilidad_por_codigo(codigo_busqueda,vulnerabilidades):
    for vulnerabilidad in vulnerabilidades:
        if codigo_busqueda == vulnerabilidad["codigo"]:
            return vulnerabilidad
    return None

def codigo_valido_modificar(nuevo_codigo, vulnerabilidad, vulnerabilidades):
    vulnerabilidad_existe = obtener_vulnerabilidad_por_codigo(nuevo_codigo,vulnerabilidades)
    if vulnerabilidad_existe is None:
        return True
    if vulnerabilidad_existe is vulnerabilidad:
        return True

    return False

def listar_vulnerabilidades(vulnerabilidades):
    if not vulnerabilidades:
        mostrar_lista_vacia()
        return
    mostrar_tabla(vulnerabilidades)


def buscar_por_categoria(categoria, vulnerabilidades):
    resultado = []
    for vulnerabilidad in vulnerabilidades:
        if categoria == vulnerabilidad['categoria']:
            resultado.append(vulnerabilidad)
    return resultado

def calcular_promedio(vulnerabilidades):
    suma = 0
    for vulnerabilidad in vulnerabilidades:
        suma += vulnerabilidad["riesgo"]

    promedio = suma / len(vulnerabilidades)
    return promedio

def obtener_mayor_riesgo(vulnerabilidades):
    mayor = 0
    for vulnerabilidad in vulnerabilidades:
        if vulnerabilidad ["riesgo"] > mayor:
            mayor = vulnerabilidad["riesgo"]

    return mayor

def contar_por_categoria(vulnerabilidades):
    red = 0
    aplicacion = 0
    sistema = 0
    for vulnerabilidad in vulnerabilidades:
        if vulnerabilidad ['categoria'] == 'RED':
            red += 1
        elif vulnerabilidad ['categoria'] == 'APLICACION':
            aplicacion += 1
        elif vulnerabilidad ['categoria'] == 'SISTEMA':
            sistema += 1
    return {
        "RED": red,
        "APLICACION": aplicacion,
        "SISTEMA" : sistema
    }

#funciones de operaciones

def registrar_vulnerabilidad (vulnerabilidades):
    codigo = pedir_codigo()
    if codigo_existe(codigo,vulnerabilidades):
        mostrar_error_codigo_existe()
        return

    descripcion = pedir_descripcion()

    categoria = pedir_categoria()
    if categoria is None:
        return

    riesgo = pedir_riesgo()

    estado = pedir_estado()
    if estado is None:
        return
# NOTA: Por autorización del profesor, se utiliza un diccionario
# para almacenar los datos de cada vulnerabilidad.
    vulnerabilidad = {
        "codigo" : codigo,
        "descripcion" : descripcion,
        "categoria" : categoria,
        "riesgo" : riesgo,
        "estado" : estado
}    
    vulnerabilidades.append(vulnerabilidad)
    guardar_datos(vulnerabilidades)
    
    mostrar_cambio_exitoso('registrada')
    

def buscar_vulnerabilidad(vulnerabilidades):
    opcion = pedir_opcion_busqueda()
    match opcion:
        case 1:
            codigo = pedir_codigo()
            resultado = obtener_vulnerabilidad_por_codigo(codigo, vulnerabilidades)
            mostrar_resultado_codigo(resultado)
        case 2:
            categoria = pedir_categoria()
            if categoria is None:
                return
            resultado = buscar_por_categoria(categoria, vulnerabilidades)
            mostrar_resultado_categoria(resultado)
        case 0:
            return None

def modificar_vulnerabilidad(vulnerabilidades):
    codigo_busqueda = pedir_codigo()
    vulnerabilidad = obtener_vulnerabilidad_por_codigo(codigo_busqueda, vulnerabilidades)
    if vulnerabilidad is None:
        mostrar_no_encontrado()
        return
    mostrar_detalle(vulnerabilidad)

    opcion = pedir_opcion_modificar()
    match opcion:
        case 1:
            nuevo_codigo = pedir_codigo()
            if codigo_valido_modificar(nuevo_codigo, vulnerabilidad, vulnerabilidades):
                vulnerabilidad["codigo"] = nuevo_codigo
                guardar_datos(vulnerabilidades)
                mostrar_cambio_exitoso('modificada')
            else:
                mostrar_error_codigo_existe()
        case 2:
            nueva_descripcion = pedir_descripcion()
            vulnerabilidad["descripcion"] = nueva_descripcion
            guardar_datos(vulnerabilidades)
            mostrar_cambio_exitoso('modificada')
        case 3:
            nueva_categoria = pedir_categoria()
            if nueva_categoria is None:
                return
            vulnerabilidad["categoria"] = nueva_categoria
            guardar_datos(vulnerabilidades)
            mostrar_cambio_exitoso('modificada')
        case 4:
            nuevo_riesgo = pedir_riesgo()
            vulnerabilidad["riesgo"] = nuevo_riesgo
            guardar_datos(vulnerabilidades)
            mostrar_cambio_exitoso('modificada')
        case 5:
            nuevo_estado = pedir_estado()
            if nuevo_estado is None:
                return
            vulnerabilidad["estado"] = nuevo_estado
            guardar_datos(vulnerabilidades)
            mostrar_cambio_exitoso('modificada')
        case 0:
            return

def eliminar_vulnerabilidad (vulnerabilidades):
    vulnerabilidad_eliminar = pedir_codigo()
    vulnerabilidad = obtener_vulnerabilidad_por_codigo(vulnerabilidad_eliminar, vulnerabilidades)
    if vulnerabilidad is None:
        mostrar_no_encontrado()
        return
    mostrar_detalle(vulnerabilidad)

    opcion = pedir_opcion_eliminar()
    match opcion:
        case 1:
            vulnerabilidades.remove(vulnerabilidad)
            guardar_datos(vulnerabilidades)
            mostrar_cambio_exitoso("eliminada")
        case 0:
            return


def estadisticas (vulnerabilidades):
    mostrar_estadisticas_titulo()

    if not vulnerabilidades:
        mostrar_lista_vacia()
        return

    promedio = calcular_promedio(vulnerabilidades)
    mayor = obtener_mayor_riesgo(vulnerabilidades)
    categorias = contar_por_categoria(vulnerabilidades)

    mostrar_estadisticas(promedio,mayor,categorias)
    regla_propia(vulnerabilidades) 


def regla_propia(vulnerabilidades):
    encontrada = False

    for vulnerabilidad in vulnerabilidades:
        riesgo = vulnerabilidad ["riesgo"]
        estado = vulnerabilidad ["estado"]

        if riesgo >= 9.0 and estado == "ABIERTA":
            encontrada = True
            mostrar_resultado_regla(vulnerabilidad)

    if not encontrada:
        mostrar_regla_no_aplica()



def main ():
    vulnerabilidades = cargar_vulnerabilidades()
    salir = False
    while not salir:
        opcion = pedir_opcion_menu()
        match opcion:
            case 1:
                registrar_vulnerabilidad (vulnerabilidades)
            case 2:
                listar_vulnerabilidades(vulnerabilidades)
            case 3:
                buscar_vulnerabilidad (vulnerabilidades)
            case 4:
                modificar_vulnerabilidad (vulnerabilidades)
            case 5:
                eliminar_vulnerabilidad (vulnerabilidades)
            case 6:
                estadisticas (vulnerabilidades)
            case 7:
                salir = True

main()




