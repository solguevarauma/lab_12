# Ejercicio 1 — Continuación del prelaboratorio
**Copia tu `biblioteca.py` original** aquí. Mantén `Libro` (titulo, autor, anio, _disponible, prestar, devolver, mostrar_info) y `Biblioteca` (libros, agregar_libro, buscar_por_titulo).
Agrega `listar_disponibles()` y `prestar_por_titulo(titulo)`. El segundo debe devolver False si el libro no existe o no está disponible. Escribe tres tests que cubran: libro encontrado, préstamo válido, repetido o inexistente.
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


#Pruebas
if __name__ == "__main__":
  
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel Garcia Marquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El principito", "Antoine de Saint-Exupery", 1943)

    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    encontrado = biblioteca.buscar_por_titulo("1984")

    if encontrado is not None:
        print("Encontrado:", encontrado.mostrar_info())
    else:
        print("Libro no encontrado.")

    primer_prestamo = encontrado.prestar()
    print("Primer préstamo realizado:", primer_prestamo)
    print("Estado tras prestar:", encontrado.mostrar_info())

    segundo_prestamo = encontrado.prestar()
    print("Segundo préstamo realizado:", segundo_prestamo)

    encontrado.devolver()
    print("Estado tras devolver:", encontrado.mostrar_info())