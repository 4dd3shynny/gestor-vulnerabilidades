# Gestor de Vulnerabilidades Detectadas

Sistema de gestión de vulnerabilidades desarrollado en Python como proyecto final de la asignatura **Fundamentos de Programación**.

## Autor

**Adderly Florentino**

## Descripción

El Gestor de Vulnerabilidades Detectadas es una aplicación de consola orientada al área de ciberseguridad. Permite registrar, consultar, modificar y eliminar vulnerabilidades de seguridad.

Cada vulnerabilidad contiene información sobre:

* Código
* Descripción
* Categoría
* Nivel de riesgo
* Estado

El programa también permite consultar estadísticas y detectar vulnerabilidades que requieren atención crítica mediante una regla propia definida para el proyecto.

## Objetivo

El objetivo del proyecto es aplicar los fundamentos de programación aprendidos durante la asignatura mediante el desarrollo de una aplicación funcional relacionada con el área de ciberseguridad.

El proyecto permite poner en práctica conceptos como:

* Variables y tipos de datos
* Condicionales
* Bucles `while` y `for`
* Funciones
* Listas
* Diccionarios
* Manejo de cadenas
* Manejo de excepciones
* Validación de datos
* `match-case`
* Contadores y acumuladores
* Banderas
* Lectura y escritura de archivos
* Persistencia de datos

## Estructura de los registros

Cada vulnerabilidad contiene exactamente cinco campos:

| Campo       | Descripción                                                |
| ----------- | ---------------------------------------------------------- |
| Código      | Identificador único de la vulnerabilidad                   |
| Descripción | Información sobre la vulnerabilidad detectada              |
| Categoría   | Área a la que pertenece la vulnerabilidad                  |
| Riesgo      | Nivel de riesgo de la vulnerabilidad, entre `0.0` y `10.0` |
| Estado      | Situación actual de la vulnerabilidad                      |

## Categorías

El sistema utiliza tres categorías:

* `RED`
* `APLICACION`
* `SISTEMA`

## Estados

Las vulnerabilidades pueden encontrarse en los siguientes estados:

* `ABIERTA`
* `CERRADA`

## Funcionalidades

### Registrar vulnerabilidades

Permite registrar una nueva vulnerabilidad introduciendo:

* Código
* Descripción
* Categoría
* Riesgo
* Estado

El programa valida los datos introducidos y verifica que el código no exista previamente.

### Mostrar vulnerabilidades

Muestra todas las vulnerabilidades registradas en forma de tabla alineada y numerada.

### Buscar vulnerabilidades

Permite realizar búsquedas mediante:

* Código exacto
* Categoría

Si no existen coincidencias, el programa informa al usuario.

### Modificar vulnerabilidades

Permite modificar individualmente:

* Código
* Descripción
* Categoría
* Riesgo
* Estado

El programa vuelve a validar el nuevo valor antes de realizar el cambio.

### Eliminar vulnerabilidades

Permite seleccionar una vulnerabilidad mediante su código y solicita confirmación antes de eliminarla.

### Estadísticas

El sistema calcula:

* Promedio de riesgo
* Mayor riesgo registrado
* Cantidad de vulnerabilidades por categoría

También aplica una regla propia para identificar vulnerabilidades que requieren atención crítica.

## Regla propia

El proyecto utiliza una regla de clasificación para identificar vulnerabilidades que requieren atención crítica.

Una vulnerabilidad requiere atención crítica cuando cumple simultáneamente las siguientes condiciones:

* Su riesgo es mayor o igual a `9.0`.
* Su estado es `ABIERTA`.

La regla combina los campos **Riesgo** y **Estado**.

Cuando una vulnerabilidad cumple ambas condiciones, el programa muestra sus detalles y la identifica como una vulnerabilidad que requiere atención crítica.

## Persistencia de datos

El programa utiliza un archivo de texto como mecanismo principal de persistencia, de acuerdo con los requisitos del proyecto.

Los registros se almacenan en:

```text
datos/datos.txt
```

Cada vulnerabilidad ocupa una línea y sus cinco campos están separados mediante el carácter `|`.

Ejemplo:

```text
VUL-001|SQL INJECTION EN LOGIN|APLICACION|9.5|ABIERTA
VUL-002|PUERTO SSH EXPUESTO|RED|7.0|ABIERTA
VUL-003|CONFIGURACION INSEGURA|SISTEMA|5.0|CERRADA
```

El programa:

1. Carga los registros desde `datos/datos.txt` al iniciar.
2. Convierte el campo de riesgo de texto a `float`.
3. Valida la estructura de cada línea.
4. Ignora las líneas vacías.
5. Informa y omite las líneas malformadas sin detener el programa.
6. Guarda los cambios después de registrar, modificar o eliminar una vulnerabilidad.

El carácter `|` no está permitido dentro de los campos y el programa lo valida antes de guardar los registros.

### Archivo JSON

Además del archivo de texto requerido por el proyecto, se mantiene una copia de los datos en formato JSON:

```text
datos/vulnerabilidades.json
```

El archivo JSON conserva una representación estructurada de los registros mediante diccionarios.

Ambos archivos se actualizan después de las operaciones que modifican los datos.

## Manejo de errores

El programa utiliza `try/except` para manejar diferentes situaciones, entre ellas:

* Archivo `datos.txt` inexistente.
* Líneas con una cantidad incorrecta de campos.
* Valores de riesgo no numéricos en el archivo.
* Entrada no numérica del usuario.
* Opciones inválidas en los menús.
* Códigos duplicados.
* Campos vacíos.
* Uso del carácter `|` dentro de los campos.
* Valores de riesgo fuera del rango permitido.

Si el archivo `datos.txt` no existe al iniciar el programa, se comienza con una lista vacía sin interrumpir la ejecución.

## Instrucciones para ejecutar

1. Clonar o descargar el repositorio.
2. Verificar que Python esté instalado.
3. Entrar en la carpeta del proyecto:

```bash
cd Gestor_Vulnerabilidades_Detectadas
```

4. Ejecutar el programa:

```bash
python main.py
```

El programa mostrará el menú principal y permitirá gestionar las vulnerabilidades.

## Estructura del proyecto

```text
Gestor_Vulnerabilidades_Detectadas/
│
├── main.py
├── README.md
│
└── datos/
    ├── datos.txt
    └── vulnerabilidades.json
```

## Nota sobre la estructura de datos

Por autorización del profesor, los registros se almacenan utilizando **diccionarios dentro de una lista**, en lugar de utilizar listas anidadas para representar los campos de cada registro.

## Uso de inteligencia artificial

Durante el desarrollo del proyecto se utilizó inteligencia artificial como herramienta de apoyo para resolver dudas, revisar código, detectar errores y recibir orientación sobre algunas implementaciones.

El diseño, integración, pruebas y comprensión del funcionamiento del programa son responsabilidad del autor.

## Información académica

Proyecto desarrollado como parte de la asignatura **Fundamentos de Programación — ITLA, 2026-C-2**.
