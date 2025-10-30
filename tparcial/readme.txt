

### Instalación
- Clonar el repositorio
- Creary activar entorno virtual 
- Instalar las dependencias con `pip install flask flask-restful flask-jwt-extended bcrypt`
- Generar el archivo de usuarios ingresando a la carpeta `data` y ejecutando
  `python generar_usuarios.py` (o bien: `python generar_usuarios.py`)
- Correr la aplicación con `python app.py` (o bien: `python3 app.py`)
- Acceder con el navegador a `localhost:5000` para utilizar la aplicación.

### Consignas Parcial
- Agregar en todos los lugares donde haya datos de libros (incluido el json), el género de cada libro (ej: poesía, novela, cuentos, historia, etc)..
- Agregar una ruta que permita ver todos los libros de un cierto género. Por ejemplo, /books/poesia debería mostrar solamente los libros de género poesía.