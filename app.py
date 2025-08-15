from flask import Flask

# Crear la aplicación Flask
app = Flask(__name__)

# Ruta principal
@app.route('/')
def index():
    return '¡Hola! Bienvenido a mi aplicación Flask.'

# Ruta dinámica que recibe el nombre en la URL
@app.route('/usuario/<nombre>')
def usuario(nombre):
    return f'Bienvenido, {nombre}!'

# Ruta fija que siempre muestra "Karen Aguinda"
@app.route('/usuario')
def usuario_fijo():
    return 'Bienvenido, Karen Aguinda!'

# Ejecutar la aplicación en modo debug
if __name__ == '__main__':
    app.run(debug=True)