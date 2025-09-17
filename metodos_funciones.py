print("========== CHULETA PYTHON ==========")

# -----------------------------
# 1. FUNCIONES INTEGRADAS ÚTILES
# -----------------------------
numeros = [3, 7, 1, 9, 4]

print("len ->", len(numeros))  # longitud
print("sum ->", sum(numeros))  # suma de todos
print("max ->", max(numeros))  # mayor valor
print("min ->", min(numeros))  # menor valor

# sorted: ordena y devuelve una copia
print("sorted ->", sorted(numeros))  

# enumerate: índice y valor
for i, num in enumerate(numeros):
    print(f"enumerate: índice={i}, valor={num}")

# any: True si alguno es verdadero
print("any ->", any([0, False, 1]))

# all: True si todos son verdaderos
print("all ->", all([1, True, "hola"]))

# zip: combinar listas
nombres = ["Ana", "Luis", "Pedro"]
edades = [22, 30, 25]
for n, e in zip(nombres, edades):
    print(f"zip -> {n} tiene {e} años")

# -----------------------------
# 2. MÉTODOS DE LISTAS
# -----------------------------
frutas = ["manzana", "pera", "uva"]

frutas.append("kiwi")  # añadir al final
print("append ->", frutas)

frutas.insert(1, "plátano")  # insertar en índice
print("insert ->", frutas)

frutas.remove("pera")  # eliminar por valor
print("remove ->", frutas)

ultimo = frutas.pop()  # elimina el último
print("pop ->", ultimo, frutas)

print("count ->", frutas.count("uva"))  # contar repeticiones

print("index ->", frutas.index("uva"))  # índice de un valor

frutas.sort()  # ordenar lista
print("sort ->", frutas)

frutas.reverse()  # invertir orden
print("reverse ->", frutas)

# -----------------------------
# 3. MÉTODOS DE STRINGS
# -----------------------------
texto = "   Hola Mundo   "

print("lower ->", texto.lower())   # minúsculas
print("upper ->", texto.upper())   # mayúsculas
print("title ->", texto.title())   # capitalizar cada palabra
print("strip ->", texto.strip())   # quitar espacios extremos
print("replace ->", texto.replace("Mundo", "Python"))

print("startswith ->", texto.strip().startswith("Hola"))
print("endswith ->", texto.strip().endswith("Mundo"))

print("split ->", texto.split())   # separar en lista
print("join ->", "-".join(["A", "B", "C"]))  # unir lista con guiones

print("find ->", texto.find("Mundo"))  # posición de "Mundo"
print("count ->", texto.count("o"))    # cuántas "o" hay

# -----------------------------
# 4. DICCIONARIOS
# -----------------------------
juegos = {
    "Zelda": "Switch",
    "Fifa": "PlayStation",
    "Minecraft": "PC"
}

print("get ->", juegos.get("Zelda"))  # obtener valor

juegos["Spiderman"] = "PS5"  # añadir
print("add ->", juegos)

juegos.pop("Fifa")  # eliminar
print("pop ->", juegos)

for clave, valor in juegos.items():
    print(f"items -> {clave} se juega en {valor}")

print("keys ->", list(juegos.keys()))    # claves
print("values ->", list(juegos.values()))  # valores

# -----------------------------
# 5. EXTRA: RANGE Y LIST COMPREHENSION
# -----------------------------
print("range ->", list(range(1, 6)))  # [1,2,3,4,5]

# List comprehension: crear lista en una línea
cuadrados = [x**2 for x in range(5)]
print("list comprehension ->", cuadrados)