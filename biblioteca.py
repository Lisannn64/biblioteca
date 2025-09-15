# biblioteca.py
MAX = 20

# Arrays estáticos
titulos = [""] * MAX
ejemplares = [0] * MAX

# n = cantidad de libros cargados hasta ahora
n = 0

def cargar(titulos, ejemplares, n, MAX):
    # Carga títulos y cantidades hasta escribir 'fin' o llenar el array
    while n < MAX:
        print("Cargar libro número", n + 1)
        titulo = input("Título (o 'fin' para terminar): ")
        if titulo == "fin":
            break
        cantidad = int(input("Cantidad de ejemplares: "))

        titulos[n] = titulo
        ejemplares[n] = cantidad
        n = n + 1

    return n  # devuelve la nueva cantidad cargada

def mostrar(titulos, ejemplares, n):
    if n == 0:
        print("Catálogo vacío")
    else:
        i = 0
        while i < n:
            print(titulos[i], "->", ejemplares[i], "copias")
            i = i + 1


def buscar(titulos, n, titulo_bus):
    # devuelve la posición del título o -1 si no está
    i = 0
    while i < n:
        if titulos[i] == titulo_bus:
            return i
        i = i + 1
    return -1

def consultar(titulos, ejemplares, n):
    if n == 0:
        print("Catálogo vacío")
        return

    titulo_bus = input("Título a consultar: ")
    pos = buscar(titulos, n, titulo_bus)

    if pos == -1:
        print("Ese título no existe en el catálogo.")
    else:
        print("Disponibilidad de", titulos[pos], ":", ejemplares[pos], "copias")

def listar_agotados(titulos, ejemplares, n):
    if n == 0:
        print("Catálogo vacío")
        return

    hay_agotados = False
    i = 0
    while i < n:
        if ejemplares[i] == 0:
            print(titulos[i])
            hay_agotados = True
        i = i + 1

    if hay_agotados == False:
        print("No hay títulos agotados.")



def agregar(titulos, ejemplares, n, MAX):
    # Agrega un libro en la próxima posición libre (n),
    # si no está lleno y si el título no existe ya.
    if n >= MAX:
        print("Catálogo lleno: no se puede agregar.")
        return n

    titulo_nuevo = input("Nuevo título: ")

    # Evitar duplicados reutilizando 'buscar'
    pos = buscar(titulos, n, titulo_nuevo)
    if pos != -1:
        print("Ese título ya existe.")
        return n

    cantidad_nueva = int(input("Cantidad de ejemplares: "))
    titulos[n] = titulo_nuevo
    ejemplares[n] = cantidad_nueva
    print("Título agregado en la posición", n + 1)
    return n + 1

def actualizar(titulos, ejemplares, n):
    if n == 0:
        print("Catálogo vacío")
        return

    titulo_bus = input("Título a actualizar (préstamo/devolución): ")
    pos = buscar(titulos, n, titulo_bus)

    if pos == -1:
        print("Ese título no existe.")
        return

    print("Ejemplares actuales:", ejemplares[pos])
    print("1) Préstamo (restar)")
    print("2) Devolución (sumar)")

    op = input("Opción: ")
    while op != "1" and op != "2":
        op = input("Elija 1 o 2: ")

    cant = int(input("Cantidad: "))

    if op == "1":
        # restar sin quedar negativo
        if cant > ejemplares[pos]:
            ejemplares[pos] = 0
        else:
            ejemplares[pos] = ejemplares[pos] - cant
    else:
        ejemplares[pos] = ejemplares[pos] + cant

    print("Nuevo total:", ejemplares[pos])

# --- PRUEBA DEL PASO 1 ---
n = cargar(titulos, ejemplares, n, MAX)
mostrar(titulos, ejemplares, n)


def menu():
    print("\n--- Menú ---")
    print("1) Cargar títulos y ejemplares")
    print("2) Mostrar catálogo")
    print("3) Consultar disponibilidad")
    print("4) Listar títulos agotados")
    print("5) Agregar un nuevo título")
    print("6) Actualizar ejemplares (préstamo / devolución)")
    print("7) Salir")

opcion = ""
while opcion != "7":
    menu()
    opcion = input("Opción: ")

    if opcion == "1":
        n = cargar(titulos, ejemplares, n, MAX)
    elif opcion == "2":
        mostrar(titulos, ejemplares, n)
    elif opcion == "3":
        consultar(titulos, ejemplares, n)
    elif opcion == "4":
        listar_agotados(titulos, ejemplares, n)
    elif opcion == "5":
        n = agregar(titulos, ejemplares, n, MAX)
    elif opcion == "6":
        actualizar(titulos, ejemplares, n)
    elif opcion == "7":
        print("Hasta luego!")
    else:
        print("Opción inválida")
