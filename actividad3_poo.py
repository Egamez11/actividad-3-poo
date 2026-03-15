# 1. Clase Base (Superclase)
class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"✅ El libro '{self.titulo}' ha sido prestado.")
        else:
            print(f"❌ Lo sentimos, '{self.titulo}' no está disponible.")

    def devolver(self):
        self.disponible = True
        print(f"ℹ️ El libro '{self.titulo}' ha sido devuelto.")

    def mostrar_info(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"📖 Libro: {self.titulo} | Autor: {self.autor} | Estado: {estado}")


# ---------------------------------------------------------
# 2. (Aplicación de Herencia)
# ---------------------------------------------------------

# 'LibroDigital' hereda de 'Libro'. 
# Reutiliza 'prestar', 'devolver' y 'mostrar_info' sin volver a escribirlos.
class LibroDigital(Libro):
    def __init__(self, titulo, autor, isbn, enlace_descarga):
        # super() asegura que los atributos de la clase base se hereden correctamente
        super().__init__(titulo, autor, isbn)
        self.enlace_descarga = enlace_descarga  # Atributo único de esta subclase

    def generar_enlace(self):
        print(f"🔗 Enlace para {self.titulo}: {self.enlace_descarga}")


# 'LibroFisico' hereda todos los miembros de 'Libro'.
class LibroFisico(Libro):
    def __init__(self, titulo, autor, isbn, pasillo):
        super().__init__(titulo, autor, isbn)
        self.pasillo = pasillo  # Atributo único de esta subclase

    def localizar_estante(self):
        print(f"📍 El libro se encuentra físicamente en el pasillo: {self.pasillo}")


# --- Bloque Principal (Prueba de Herencia) ---
if __name__ == "__main__":
    # Instanciamos las subclases
    mi_ebook = LibroDigital("Python Basics", "Real Python", "123-456", "http://descarga.ai")
    mi_fisico = LibroFisico("Clean Code", "Robert Martin", "789-012", "Sección A-1")

    print("--- Prueba de Métodos Heredados ---")
    # Estos métodos no existen en LibroDigital, pero se usan gracias a la HERENCIA
    mi_ebook.mostrar_info() 
    mi_ebook.prestar()
    
    # Probando atributos y métodos únicos
    mi_ebook.generar_enlace()
    mi_fisico.localizar_estante()