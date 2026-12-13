import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv
from modelo.dao.usuario_dao import UsuarioDAO

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'clave_por_defecto_insegura')

usuario_dao = UsuarioDAO()

def login_required(f):
    @wraps(f)
    def decorador(*args, **kwargs):
        if 'usuario' not in session:
            flash('Debes iniciar sesión para acceder a esta sección.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorador

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/servicios')
def servicios():
    return render_template('servicios.html')

@app.route('/contactos')
def contactos():
    return render_template('contactos.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'usuario' in session:
        return redirect(url_for('menu'))

    if request.method == 'POST':
        nickname = request.form.get('nickname', '')
        password = request.form.get('password', '')

        try:
            usuario_valido = usuario_dao.validar(nickname, password)
        except Exception as e:
            return render_template('errorbd.html', error=str(e))

        if usuario_valido:
            session['usuario'] = usuario_valido['nickname']
            session['nombre'] = usuario_valido['nombre']
            flash(f"Bienvenido, {usuario_valido['nombre']}.", 'success')
            return redirect(url_for('menu'))
        else:
            flash('Usuario o contraseña incorrectos.', 'danger')

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente.', 'info')
    return redirect(url_for('login'))

@app.route('/menu')
@login_required
def menu():
    return render_template('menu.html')

@app.route('/productos')
@login_required
def productos():
    return render_template('productos.html')

if __name__ == '__main__':
    app.run(debug=True)