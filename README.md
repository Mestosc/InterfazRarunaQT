# 🐍 Proyecto de Interfaz Gráfica con PyQt6

¡Un ejemplo sencillo para crear tu primera aplicación de escritorio con Python! 🚀

---

## `main.py`: 🏗️ La Ventana Principal

Este archivo construye la interfaz que ves y usas. Es el "esqueleto" de la aplicación.

*   **🛠️ Herramientas**: Importa todos los componentes visuales (`Widgets`) de `PyQt6` como si fueran piezas de LEGO.
*   **📝 `VentanaPrincipal`**: Es el plano de nuestra ventana. Define qué elementos contendrá y cómo se organizarán.
*   **🧩 Widgets Creados**:
    *   `QTableView`: Una tabla para mostrar datos.
    *   `QComboBox`: Un menú desplegable para elegir opciones.
    *   `QLineEdit`: Cajas de texto para escribir (¡una es para contraseñas 🔒!).
    *   `QTextEdit`: Un área para mostrar mensajes de varias líneas.
*   **📏 Organización (`Layouts`)**: Usa `QGridLayout` para colocar cada widget en su sitio, como en una cuadrícula.
*   **⚡ Interactividad (Señales y Slots)**: ¡La magia de las GUIs! Conectamos acciones del usuario a funciones.
    *   **Ejemplo**: Cuando escribes en un `QLineEdit` (`textChanged`), se llama a la función `txt_changed` para que muestre ese texto en el `QTextEdit`.
*   **🚀 Lanzamiento**: El bloque `if __name__ == "__main__":` inicia la aplicación y la mantiene en ejecución para que puedas interactuar con ella.

---

## `modeloTabla.py`: 🧠 El Cerebro de la Tabla

Este archivo se encarga de la **lógica y los datos** que se muestran en la tabla (`QTableView`). Separa los datos de su presentación (un concepto clave llamado Modelo-Vista).

*   **📊 `ModeloTabla`**: Es una clase que le dice a la `QTableView` qué mostrar y cómo mostrarlo. La tabla le hace preguntas, y el modelo responde.
*   **❓ Preguntas que responde el modelo**:
    *   `rowCount()`: ¿Cuántas filas tienes?
    *   `columnCount()`: ¿Y cuántas columnas?
    *   `data()`: ¿Qué información va en la celda `(fila, columna)`? Esta es la parte más interesante, ya que depende del "rol":
        *   **`DisplayRole` (Qué mostrar)**: Devuelve el texto de la celda. ¡Aquí es donde se decide si mostrar "🧬" (vivo) o "🪦" (fallecido)!
        *   **`BackgroundRole` (Color de fondo)**: Pinta el fondo de la celda de `lightblue` si el género es "Masculino" o `pink` si es "Femenino".
        *   **`ForegroundRole` (Color del texto)**: Pone el emoji "🪦" de color rojo para destacarlo.

Al usar un modelo, el código de la ventana (`main.py`) se mantiene simple, y toda la lógica de cómo se ven los datos está organizada en `modeloTabla.py`.