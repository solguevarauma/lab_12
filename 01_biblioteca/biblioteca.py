"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if not self._disponible:
            return False
        self._disponible = False
        return True

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"{self.titulo} - {self.autor} ({self.anio}) | Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                return libro
        return None

    def listar_disponibles(self):
        disponibles = []
        for libro in self.libros:
            # Respetamos el encapsulamiento verificando su estado mediante mostrar_info()
            if "Estado: Disponible" in libro.mostrar_info():
                disponibles.append(libro)
        return disponibles

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        return libro.prestar()
    


# Pruebas
if __name__ == "__main__":
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel Garcia Marquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El principito", "Antoine de Saint-Exupery", 1943)

    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    # Test 1: Libro encontrado
    print("--- Test 1: Libro encontrado ---")
    encontrado = biblioteca.buscar_por_titulo("1984")
    if encontrado is not None:
        print("Encontrado:", encontrado.mostrar_info())
    else:
        print("Libro no encontrado.")

    # Test 2: Préstamo válido (y verificación en listar_disponibles)
    print("\n--- Test 2: Préstamo válido ---")
    prestamo_valido = biblioteca.prestar_por_titulo("1984")
    print("Préstamo realizado ('1984'):", prestamo_valido)
    print("Libros disponibles ahora:")
    for libro in biblioteca.listar_disponibles():
        print(" -", libro.mostrar_info())

    # Test 3: Préstamo repetido o de libro inexistente
    print("\n--- Test 3: Préstamo repetido e inexistente ---")
    prestamo_repetido = biblioteca.prestar_por_titulo("1984")
    print("Intento de préstamo repetido ('1984'):", prestamo_repetido)

    prestamo_inexistente = biblioteca.prestar_por_titulo("Don Quijote")
    print("Intento de préstamo inexistente ('Don Quijote'):", prestamo_inexistente)