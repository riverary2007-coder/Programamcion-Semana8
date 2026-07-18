# 🍽️ Restaurante App UEA

## Autor

**Nombre:** ARELY DANAE RIVERA PACHECO

---

# Descripción

Restaurante App es una aplicación desarrollada en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar y listar productos, bebidas y clientes mediante un menú interactivo ejecutado desde la consola.

El proyecto fue desarrollado siguiendo una arquitectura modular y aplicando los principios SOLID solicitados en la asignatura.

---

# Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py

README.md
```

---

# Responsabilidad de cada clase

## Producto

Representa un producto del restaurante.

Atributos:

- Código
- Nombre
- Categoría
- Precio
- Disponible

Método:

- mostrar_informacion()

---

## Bebida

Hereda de Producto.

Agrega información específica como:

- Tamaño
- Tipo de envase

Sobrescribe el método:

- mostrar_informacion()

---

## Cliente

Representa un cliente registrado.

Atributos:

- Identificación
- Nombre
- Correo

Método:

- mostrar_informacion()

---

## Restaurante

Es la clase encargada de administrar el sistema.

Permite:

- Registrar productos
- Registrar bebidas
- Registrar clientes
- Listar productos
- Listar clientes
- Validar códigos repetidos
- Validar identificaciones repetidas

---

## main.py

Es el punto de entrada del programa.

Se encarga únicamente de:

- Mostrar el menú
- Solicitar datos mediante input()
- Crear objetos
- Llamar a los métodos del servicio Restaurante

---

# Relación entre Producto y Bebida

La clase Bebida hereda de Producto porque una bebida representa un tipo específico de producto dentro del restaurante.

Gracias a la herencia, una Bebida puede utilizar todas las características de Producto e incorporar atributos propios como tamaño y tipo de envase.

Esto permite reutilizar código y mantener una estructura organizada.

---

# Principios SOLID aplicados

## S — Principio de Responsabilidad Única (SRP)

Cada clase posee una única responsabilidad.

- Producto representa productos.
- Bebida representa bebidas.
- Cliente representa clientes.
- Restaurante administra las colecciones.
- main.py controla la interacción con el usuario.

---

## O — Principio Abierto/Cerrado (OCP)

El sistema puede ampliarse mediante nuevas clases derivadas sin modificar el funcionamiento de Restaurante.

La clase Bebida amplía las funcionalidades de Producto sin alterar la lógica existente.

---

## L — Principio de Sustitución de Liskov (LSP)

Los objetos Bebida pueden utilizarse como objetos Producto.

La colección de productos almacena tanto Productos como Bebidas utilizando el mismo método mostrar_informacion() sin emplear condiciones especiales.

---

# Cómo ejecutar el proyecto

1. Abrir el proyecto en Visual Studio Code.
2. Verificar que Python esté instalado.
3. Abrir una terminal.
4. Ubicarse en la carpeta restaurante_app.
5. Ejecutar:

```bash
python main.py
```

---

# Funcionalidades

✔ Registrar productos.

✔ Registrar bebidas.

✔ Registrar clientes.

✔ Listar productos.

✔ Listar clientes.

✔ Validar códigos repetidos.

✔ Validar identificaciones repetidas.

✔ Aplicar herencia.

✔ Aplicar polimorfismo.

✔ Arquitectura modular.

---

# Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos
- Arquitectura Modular
- Principios SOLID

---

# Reflexión

La aplicación de los principios SOLID permite desarrollar programas más organizados, reutilizables y fáciles de mantener. La separación de responsabilidades entre las clases facilita futuras ampliaciones del sistema sin afectar el código existente. Además, la utilización de herencia y polimorfismo mejora la reutilización del código y favorece un diseño más limpio y escalable.