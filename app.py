from flask import Flask, render_template, request, redirect
from Conexion.conexion import obtener_conexion

app = Flask(__name__)

# MOSTRAR USUARIOS
@app.route('/')
def inicio():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    conexion.close()

    return render_template('index.html', usuarios=usuarios)


# AGREGAR USUARIO
@app.route('/agregar', methods=['POST'])
def agregar():

    nombre = request.form['nombre']
    mail = request.form['mail']
    password = request.form['password']

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = "INSERT INTO usuarios (nombre, mail, password) VALUES (%s,%s,%s)"
    valores = (nombre, mail, password)

    cursor.execute(sql, valores)
    conexion.commit()

    conexion.close()

    return redirect('/')


# ELIMINAR USUARIO
@app.route('/eliminar/<int:id>')
def eliminar(id):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM usuarios WHERE id_usuario=%s", (id,))
    conexion.commit()

    conexion.close()

    return redirect('/')


# MOSTRAR FORMULARIO EDITAR
@app.route('/editar/<int:id>')
def editar(id):

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE id_usuario=%s", (id,))
    usuario = cursor.fetchone()

    conexion.close()

    return render_template('editar.html', usuario=usuario)


# ACTUALIZAR USUARIO
@app.route('/actualizar', methods=['POST'])
def actualizar():

    id_usuario = request.form['id']
    nombre = request.form['nombre']
    mail = request.form['mail']
    password = request.form['password']

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    sql = """
    UPDATE usuarios
    SET nombre=%s, mail=%s, password=%s
    WHERE id_usuario=%s
    """

    valores = (nombre, mail, password, id_usuario)

    cursor.execute(sql, valores)
    conexion.commit()

    conexion.close()

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
    