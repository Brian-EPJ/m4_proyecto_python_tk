# Sistema de Gestión de Clientes - Proyecto POO Python - Modulo 4

### 👨‍💻 Autor
- Brian Pradenas
- Desarrollador de Software
- Este proyecto fue creado con fines académicos

Este proyecto es una aplicación de escritorio desarrollada en Python orientada a aplicar los conceptos fundamentales de la Programación Orientada a Objetos (POO).

## Características Implementadas

### 1. Paradigma de Orientación a Objetos
- **Clases y Objetos:** Se implementó una clase base `Cliente` y se instancian objetos en la GUI.
- **Encapsulación:** Los atributos sensibles como `email`, `telefono`, `direccion` y `rut_empresa` están protegidos (`_atributo`) y se acceden mediante propiedades (`@property`).
- **Validaciones Avanzadas:** Dentro de los métodos *setter*, se levantan excepciones si los datos no cumplen los formatos esperados. Destaca la implementación del **algoritmo matemático Módulo 11** para validar estrictamente que el RUT ingresado para clientes corporativos sea real.
- Cabe notar que `nivel_vip` (en `ClientePremium`) es un atributo público simple, sin `@property` ni validación propia — a diferencia de `rut_empresa`, que sí pasa por un setter con validación estricta.
- **Métodos Especiales (Magics):** 
  - `__str__`: Facilita la impresión del objeto.
  - `__eq__`: Permite comparar si dos clientes son el mismo basado en su identificador.

### 2. Herencia y Polimorfismo
- Se crearon tres subclases: `ClienteRegular`, `ClientePremium` y `ClienteCorporativo` que heredan de `Cliente`.
- Se utiliza el método `super().__init__()` para inicializar los atributos de la clase padre sin repetir código.
- **Polimorfismo:** El método `obtener_beneficios()` está sobrescrito en cada subclase, entregando distintos resultados dependiendo de la instancia utilizada, lo cual se evidencia al presionar el botón "Ver Beneficio" en la GUI. Además, el método `a_texto()` guarda información diferenciada según el tipo de cliente.

### 3. Manejo de Errores y Excepciones
- Se creó el archivo `excepciones.py` con una jerarquía de dos niveles: `ErrorValidacion` hereda directamente de `Exception`, y de ella heredan cinco excepciones específicas: `EmailInvalidoError`, `TelefonoInvalidoError`, `DireccionInvalidaError`, `RutInvalidoError` y `ClienteDuplicadoError`.
- En la interfaz de usuario (`gui.py`), se utilizan bloques `try/except` para capturar estos errores y mostrar advertencias amigables al usuario utilizando `messagebox`.
- Se previenen errores de duplicidad validando que no se puedan crear dos clientes con el mismo ID; si ocurre, se lanza `ClienteDuplicadoError`.
- La validación del RUT  lanza específicamente `RutInvalidoError` cuando el dígito verificador no coincide o el formato es incorrecto.

### 4. Persistencia de Datos
- Las operaciones CRUD se guardan en el archivo `clientes.txt` mediante las funciones `guardar_clientes()` y `cargar_clientes()`, definidas en un módulo independiente, `persistencia.py`, que `gui.py` importa y utiliza (no son métodos de `AplicacionClientes`).
- Se utiliza el gestor de contexto `with open(...)` para asegurar que el archivo se abre, se lee/edita y se cierra correctamente bajo cualquier circunstancia.
- `cargar_clientes()` reconstruye dinámicamente el objeto correcto (`ClienteRegular`, `ClientePremium` o `ClienteCorporativo`) según el tipo guardado en cada línea del archivo.

### 5. Interfaz Gráfica (GUI)
- Implementada usando el módulo estándar `tkinter`.
- **Arquitectura Limpia:** La ventana principal funciona como un panel de control limpio que visualiza los datos mediante un `Treeview`.
- **Ventanas Modales:** Se implementaron ventanas emergentes (`Toplevel`) para la creación y edición de clientes, mejorando la experiencia de usuario.
- **Formularios Dinámicos:** La interfaz reacciona en tiempo real; al cambiar el tipo de cliente en el formulario, se muestran u ocultan campos de captura de datos específicos (como "Nivel VIP" o "RUT").

### 6. Explicación Diagrama UML
**Visibilidad (Encapsulación):**
El signo menos (-) indica que los atributos son privados/protegidos (ej: -_email, -_telefono). En Python lo logramos con las propiedades (los getters y setters).
El signo más (+) indica que los métodos son públicos y pueden ser llamados desde fuera de la clase (ej: + obtener_beneficios()).

**Herencia (Flechas con punta blanca vacía ◁--):**
Se observa claramente cómo ClienteRegular, ClientePremium y ClienteCorporativo heredan de la clase padre Cliente.
Las excepciones personalizadas siguen una jerarquía de dos niveles: Exception ◁-- ErrorValidacion, y de ErrorValidacion heredan EmailInvalidoError, TelefonoInvalidoError, DireccionInvalidaError, RutInvalidoError y ClienteDuplicadoError.

**Polimorfismo:**
Queda evidenciado al ver que el método obtener_beneficios() está presente tanto en la clase base como en todas las clases hijas (sobrescritura de métodos).

**Agregación (Rombo vacío ◇--):**
La clase AplicacionClientes (la GUI) tiene una relación de agregación con Cliente. Esto significa que la aplicación "contiene" una lista de múltiples clientes para poder funcionar (- clientes : list~Cliente~).

**Dependencia (Flecha punteada ⇢):**
AplicacionClientes depende del módulo persistencia para guardar/cargar datos, y persistencia a su vez depende de ClienteRegular, ClientePremium y ClienteCorporativo para reconstruir los objetos al leer el archivo.

## Cómo ejecutar el proyecto
1. Asegúrate de tener Python 3.x instalado.
2. Descarga todos los archivos en una misma carpeta.
3. Ejecuta el archivo principal  "main.py" desde la terminal:
   ```bash
   python main.py