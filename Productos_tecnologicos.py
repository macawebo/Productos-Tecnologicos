

# --- IMPORTS ---
# Importamos los módulos necesarios para el funcionamiento del programa
import os           # Para verificar si los archivos existen
import json         # Para guardar y leer datos en formato estructurado
import matplotlib.pyplot as plt  # Para generar el gráfico de barras


# =============================================================================
# CONSTANTES - Nombres de los archivos donde se guardan los datos
# =============================================================================
ARCHIVO_CLIENTES   = "clientes.json"
ARCHIVO_PRODUCTOS  = "productos.json"


# =============================================================================
# Funciones responsables de leer y escribir datos en archivos .json
# =============================================================================

def cargar_datos(nombre_archivo: str) -> list:
    """
    Lee y retorna los datos almacenados en un archivo JSON.
    Si el archivo no existe, retorna una lista vacía.
    Parámetro: nombre_archivo (str) - ruta del archivo a leer.
    """
    # Verificamos si el archivo existe antes de abrirlo
    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)   # Cargamos la lista guardada
    return []   # Si no existe, lista vacía (primera ejecución)


def guardar_datos(nombre_archivo: str, datos: list) -> None:
    """
    Escribe/sobreescribe los datos en el archivo JSON indicado.
    Parámetro: nombre_archivo (str) - ruta del archivo destino.
    Parámetro: datos (list)        - lista de diccionarios a guardar.
    """
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        # indent=4 hace el archivo legible si se abre manualmente
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


# =============================================================================
# Funciones para validar entradas del usuario antes de registrar datos
# =============================================================================

def rut_existe(rut: str, lista_clientes: list) -> bool:
    """
    Verifica si un RUT ya está registrado en la lista de clientes.
    Retorna True si existe, False en caso contrario.
    """
    for cliente in lista_clientes:
        if cliente["rut"] == rut:
            return True
    return False


def obtener_cliente(rut: str, lista_clientes: list) -> dict | None:
    """
    Busca y retorna el diccionario del cliente que coincide con el RUT.
    Retorna None si no se encuentra.
    """
    for cliente in lista_clientes:
        if cliente["rut"] == rut:
            return cliente
    return None


def validar_entero_positivo(mensaje: str) -> int:
    """
    Pide un número entero positivo al usuario en un bucle hasta que sea válido.
    Evita que el programa crashee con entradas no numéricas.
    """
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("El valor debe ser mayor a 0.")
        except ValueError:
            print("Ingrese un número entero válido.")


def validar_float_positivo(mensaje: str) -> float:
    """
    Pide un número real (float) positivo al usuario en un bucle hasta que sea válido.
    Usado para campos como precio y presupuesto.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("El valor debe ser mayor a 0.")
        except ValueError:
            print("Ingrese un número válido.")
def es_numero(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

# =============================================================================
# MÓDULO 3: INGRESO DE DATOS
# Funciones para registrar clientes y productos solicitados
# =============================================================================

def ingresar_cliente(lista_clientes: list) -> None:
    """
    Solicita los datos de un nuevo cliente, valida que el RUT no esté duplicado
    y lo agrega a la lista. Luego guarda el archivo actualizado.
    Modifica la lista_clientes directamente (paso por referencia).
    """
    print("\nIngrese los siguientes datos:")

    # Validamos RUT único antes de continuar
    while True:
        rut = input("Rut: ").strip()
        if es_numero(rut):
            break
        elif rut_existe(rut, lista_clientes):
            print(f"El RUT {rut} ya está registrado.")
        else:
            print("Ingrese un nuevo rut con números válidos.")

    # Recopilamos el resto de los campos del cliente
    while True:
        nombres      = input("Nombres: ").strip()
        if nombres.isalpha():
            break
        else:
            print("Debe ingresar solo letras")
    while True:
        apellido_pat = input("Apellido paterno: ").strip()
        if apellido_pat.isalpha():
            break
        else:
            print("Debe ingresar solo letras")
    while True:
        apellido_mat = input("Apellido materno: ").strip()
        if apellido_mat.isalpha():
            break
        else:
            print("Debe ingresar solo letras")
    while True:
        telefono     = input("Teléfono: ").strip()
        if es_numero(telefono):
            break
        else:
            print("Ingrese un número telefonico con números validos")
    email            = input("Email: ").strip()
    direccion        = input("Dirección: ").strip()
    presupuesto      = validar_float_positivo("Presupuesto disponible: ")

    # Creamos el diccionario del cliente con todos sus campos
    nuevo_cliente = {
        "rut":            rut,
        "nombres":        nombres,
        "apellido_pat":   apellido_pat,
        "apellido_mat":   apellido_mat,
        "telefono":       telefono,
        "email":          email,
        "direccion":      direccion,
        "presupuesto":    presupuesto
    }

    # Agregamos a la lista en memoria y persistimos en disco
    lista_clientes.append(nuevo_cliente)
    guardar_datos(ARCHIVO_CLIENTES, lista_clientes)
    print("Cliente registrado exitosamente.")


def ingresar_producto(lista_clientes: list, lista_productos: list) -> None:
    """
    Solicita los datos de un producto solicitado por un cliente.
    Valida:
      - Que el RUT exista en el sistema.
      - Que la cantidad no supere el stock disponible.
      - Que el presupuesto del cliente alcance para el total de la compra.
    Modifica lista_productos y el presupuesto del cliente en lista_clientes.
    """
    print("\nIngrese los siguientes datos")

    # Verificamos que el RUT pertenezca a un cliente registrado
    while True:
        rut = input("Rut: ").strip()
        cliente = obtener_cliente(rut, lista_clientes)
        if cliente is None:
            print(f"El RUT {rut} no está registrado. Registre al cliente primero.")
        else:
            break

    # Recopilamos información del producto
    codigo     = input("Código del producto: ").strip()
    nombre     = input("Nombre del producto: ").strip()
    categoria  = input("Categoría: ").strip()
    marca      = input("Marca: ").strip()
    modelo     = input("Modelo: ").strip()
    stock      = validar_entero_positivo("Stock disponible: ")
    precio     = validar_float_positivo("Precio: ")

    # --- Validación de cantidad vs stock disponible ---
    while True:
        cantidad = validar_entero_positivo("Cantidad solicitada: ")
        if cantidad > stock:
            # Avisamos al usuario y pedimos una nueva cantidad
            print(f"  La cantidad solicitada muy alta, el stock disponible es de: {stock}")
        else:
            break

    # --- Validación de presupuesto suficiente ---
    monto_total = precio * cantidad
    while monto_total > cliente["presupuesto"]:
        print(f"  Su presupuesto disponible es de {cliente['presupuesto']:.0f}, "
              f"el monto de la compra es de {monto_total:.0f}")
        # Pedimos nueva cantidad hasta que el presupuesto alcance
        while True:
            cantidad = validar_entero_positivo("Cantidad solicitada: ")
            if cantidad > stock:
                print(f"  La cantidad solicitada muy alta, el stock disponible es de: {stock}")
            else:
                break
        monto_total = precio * cantidad

    # Descontamos el monto del presupuesto del cliente (actualización en la lista)
    cliente["presupuesto"] -= monto_total
    guardar_datos(ARCHIVO_CLIENTES, lista_clientes)  # Guardamos presupuesto actualizado

    # Construimos el registro del producto solicitado
    nuevo_producto = {
        "rut":      rut,
        "codigo":   codigo,
        "nombre":   nombre,
        "categoria": categoria,
        "marca":    marca,
        "modelo":   modelo,
        "stock":    stock,
        "precio":   precio,
        "cantidad": cantidad
    }

    lista_productos.append(nuevo_producto)
    guardar_datos(ARCHIVO_PRODUCTOS, lista_productos)
    print("Producto registrado exitosamente.")


# =============================================================================
# MÓDULO 4: VISUALIZACIÓN EN CONSOLA
# Funciones para mostrar clientes y productos con formato legible
# =============================================================================

def visualizar_clientes(lista_clientes: list) -> None:
    """
    Muestra en consola todos los clientes registrados con sus datos completos.
    Si la lista está vacía, informa al usuario.
    """
    print("\nVisualizar datos de los clientes")
    if not lista_clientes:
        print("  No hay clientes registrados.")
        return

    # Iteramos sobre cada cliente e imprimimos sus atributos
    for c in lista_clientes:
        print(f"\nRut: {c['rut']}")
        print(f"Nombres: {c['nombres']}")
        print(f"Apellido paterno: {c['apellido_pat']}")
        print(f"Apellido materno: {c['apellido_mat']}")
        print(f"Teléfono: {c['telefono']}")
        print(f"Email: {c['email']}")
        print(f"Dirección: {c['direccion']}")
        print(f"Presupuesto disponible: {c['presupuesto']:.0f}")


def visualizar_productos(lista_productos: list) -> None:
    """
    Muestra en consola todos los productos solicitados con sus datos completos.
    Si la lista está vacía, informa al usuario.
    """
    print("\nVisualizar datos de productos solicitados:")
    if not lista_productos:
        print("  No hay productos solicitados registrados.")
        return

    # Iteramos sobre cada producto e imprimimos sus atributos
    for p in lista_productos:
        print(f"\nRut: {p['rut']}")
        print(f"Código del producto: {p['codigo']}")
        print(f"Nombre del producto: {p['nombre']}")
        print(f"Categoría: {p['categoria']}")
        print(f"Marca: {p['marca']}")
        print(f"Modelo: {p['modelo']}")
        print(f"Stock disponible: {p['stock']}")
        print(f"Precio: {p['precio']:.0f}")
        print(f"Cantidad solicitada: {p['cantidad']}")


# =============================================================================
# MÓDULO 5: GRÁFICO
# Genera un gráfico de barras con matplotlib mostrando el presupuesto por cliente
# =============================================================================

def mostrar_grafico(lista_clientes: list) -> None:
    """
    Genera y muestra un gráfico de barras con el presupuesto disponible
    de cada cliente registrado usando matplotlib.
    """
    if not lista_clientes:
        print("  No hay clientes para graficar.")
        return

    # Extraemos los nombres (primer nombre + apellido paterno) y presupuestos
    nombres      = [f"{c['nombres'].split()[0]} {c['apellido_pat']}" for c in lista_clientes]
    presupuestos = [c["presupuesto"] for c in lista_clientes]

    # Creamos la figura y configuramos el gráfico
    plt.figure(figsize=(8, 5))
    plt.bar(nombres, presupuestos, color="steelblue")   # Barras en azul

    # Etiquetas y título del gráfico
    plt.title("Gráfico de Barras")
    plt.xlabel("Clientes")
    plt.ylabel("Presupuesto")

    plt.tight_layout()   # Ajusta los márgenes automáticamente
    plt.show()           # Muestra la ventana con el gráfico


# =============================================================================
# MÓDULO 6: MENÚ PRINCIPAL
# Función que controla el flujo principal del programa con un bucle while
# =============================================================================

def mostrar_menu() -> None:
    """Imprime el menú principal del sistema en consola."""
    print("\n" + "=" * 50)
    print("  SISTEMA DE SOLICITUD DE PRODUCTOS TECNOLÓGICOS")
    print("=" * 50)
    print("1. Ingresar datos de clientes")
    print("2. Ingresar productos solicitados")
    print("3. Visualizar datos de clientes")
    print("4. Visualizar productos solicitados")
    print("5. Visualizar gráfico del presupuesto disponible de los clientes")
    print("6. Salir del programa")


def ejecutar_menu() -> None:
    """
    Función principal que carga los datos desde archivos al inicio,
    muestra el menú en un bucle y delega cada opción a su función correspondiente.
    El bucle termina cuando el usuario selecciona la opción 6.
    """
    # --- Cargamos datos persistidos desde archivos (si existen) ---
    lista_clientes  = cargar_datos(ARCHIVO_CLIENTES)
    lista_productos = cargar_datos(ARCHIVO_PRODUCTOS)

    # Bucle principal del programa
    while True:
        mostrar_menu()

        opcion = input("\nSeleccione su opción: ").strip()

        # Evaluamos la opción ingresada y llamamos a la función correspondiente
        if opcion == "1":
            ingresar_cliente(lista_clientes)

        elif opcion == "2":
            ingresar_producto(lista_clientes, lista_productos)

        elif opcion == "3":
            visualizar_clientes(lista_clientes)

        elif opcion == "4":
            visualizar_productos(lista_productos)

        elif opcion == "5":
            mostrar_grafico(lista_clientes)

        elif opcion == "6":
            print("\nFin de la ejecución del programa")
            break   # Salimos del bucle y terminamos el programa

        else:
            # Opción no válida: informamos y volvemos al menú
            print("  ⚠ Opción no válida. Ingrese un número del 1 al 6.")


# =============================================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# Este bloque se ejecuta solo cuando el script se corre directamente,
# no cuando es importado como módulo por otro archivo.
# =============================================================================
if __name__ == "__main__":
    ejecutar_menu()
