# Actividad Formativa 3: Aplicación de Herencia en POO

Este proyecto es una extensión de la aplicación de gestión de biblioteca, donde se implementa el concepto de **Herencia** para optimizar la estructura del código y permitir la especialización de objetos.

## 🚀 Nuevos Conceptos Aplicados

A diferencia de la versión anterior, esta entrega se enfoca en la jerarquía de clases:

* **Herencia:** Creación de clases derivadas (`LibroDigital` y `LibroFisico`) que heredan atributos y métodos de la clase base `Libro`.
* **Reutilización de Código:** Uso de la función `super().__init__()` para invocar el constructor de la superclase.
* **Especialización:** Inclusión de atributos únicos (`enlace_descarga`, `pasillo`) y métodos exclusivos para cada tipo de libro.
* **Control de Versiones:** Manejo de ramas (`branches`) en Git para separar el desarrollo de nuevas funcionalidades.

## 🛠️ Estructura del Código

1.  **Clase Base (`Libro`):** Define las propiedades generales (Título, Autor, ISBN).
2.  **Clase `LibroDigital`:** Extiende a `Libro` y añade gestión de enlaces de descarga.
3.  **Clase `LibroFisico`:** Extiende a `Libro` y añade localización por pasillos.

## 📋 Instrucciones de Ejecución

1. Asegúrate de tener instalado Python 3.x.
2. Clona el repositorio y cámbiate a la rama de herencia:
   ```bash
   git clone [https://github.com/tu_usuario/tu_repositorio.git](https://github.com/tu_usuario/tu_repositorio.git)
   git checkout feature-herencia
