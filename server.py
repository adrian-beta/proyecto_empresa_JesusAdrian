import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv
from modelo.dao.usuario_dao import UsuarioDAO
from modelo.dao.producto_dao import ProductoDAO

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'clave_por_defecto_insegura')

usuario_dao = UsuarioDAO()
producto_dao = ProductoDAO()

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

# --- FASE 4 Y 6: CRUD, BÚSQUEDA Y RESUMEN DE PRODUCTOS ---

def _calcular_resumen_productos(lista):
    total_productos = len(lista)
    valor_inventario = sum(p['precio'] * p['existencia'] for p in lista)
    stock_bajo = sum(1 for p in lista if p['existencia'] <= 5)
    return total_productos, valor_inventario, stock_bajo

@app.route('/productos')
@login_required
def productos():
    busqueda = request.args.get('q', '').strip().lower()
    filtro_stock = request.args.get('stock', '')
    try:
        lista_productos = producto_dao.consultar()
        total_productos, valor_inventario, stock_bajo = _calcular_resumen_productos(lista_productos)

        if busqueda:
            lista_productos = [
                p for p in lista_productos
                if busqueda in p['clave'].lower()
                or busqueda in p['descripcion'].lower()
                or busqueda in p['unidad'].lower()
            ]
        if filtro_stock == 'bajo':
            lista_productos = [p for p in lista_productos if p['existencia'] <= 5]

        return render_template(
            'productos.html',
            productos=lista_productos,
            producto_editar=None,
            busqueda=request.args.get('q', ''),
            filtro_stock=filtro_stock,
            total_productos=total_productos,
            valor_inventario=valor_inventario,
            stock_bajo=stock_bajo
        )
    except Exception as e:
        return render_template('errorbd.html', error=str(e))

@app.route('/productos/guardar', methods=['POST'])
@login_required
def guardar_producto():
    clave = request.form.get('clave', '').strip()
    descripcion = request.form.get('descripcion', '').strip()
    unidad = request.form.get('unidad', '').strip()
    precio = request.form.get('precio', 0)
    existencia = request.form.get('existencia', 0)
    accion = request.form.get('accion', 'insertar')

    try:
        if accion == 'modificar':
            aviso = producto_dao.modificar(clave, descripcion, unidad, precio, existencia)
        else:
            aviso = producto_dao.insertar(clave, descripcion, unidad, precio, existencia)
        flash(aviso, 'success')
    except Exception as e:
        flash(f'Error al guardar producto: {str(e)}', 'danger')

    return redirect(url_for('productos'))

@app.route('/productos/editar/<clave>')
@login_required
def editar_producto(clave):
    try:
        lista_productos = producto_dao.consultar()
        total_productos, valor_inventario, stock_bajo = _calcular_resumen_productos(lista_productos)
        producto_editar = producto_dao.buscar(clave)
        if not producto_editar:
            flash('No se encontró el producto solicitado.', 'warning')
            return redirect(url_for('productos'))
        return render_template(
            'productos.html',
            productos=lista_productos,
            producto_editar=producto_editar,
            busqueda='',
            filtro_stock='',
            total_productos=total_productos,
            valor_inventario=valor_inventario,
            stock_bajo=stock_bajo
        )
    except Exception as e:
        return render_template('errorbd.html', error=str(e))

@app.route('/productos/eliminar/<clave>', methods=['POST'])
@login_required
def eliminar_producto(clave):
    try:
        aviso = producto_dao.eliminar(clave)
        flash(aviso, 'info')
    except Exception as e:
        flash(f'Error al eliminar producto: {str(e)}', 'danger')
    return redirect(url_for('productos'))

# --- FASE 5 Y 6: CRUD Y BÚSQUEDA DE USUARIOS ---

@app.route('/usuarios')
@login_required
def usuarios():
    busqueda = request.args.get('q', '').strip().lower()
    try:
        lista_usuarios = usuario_dao.consultar()
        if busqueda:
            lista_usuarios = [
                u for u in lista_usuarios
                if busqueda in u['nickname'].lower() or busqueda in u['nombre'].lower()
            ]
        return render_template(
            'usuarios.html',
            usuarios=lista_usuarios,
            usuario_editar=None,
            busqueda=request.args.get('q', '')
        )
    except Exception as e:
        return render_template('errorbd.html', error=str(e))

@app.route('/usuarios/guardar', methods=['POST'])
@login_required
def guardar_usuario():
    nickname = request.form.get('nickname', '').strip()
    nombre = request.form.get('nombre', '').strip()
    password = request.form.get('password', '').strip()
    accion = request.form.get('accion', 'insertar')

    try:
        if accion == 'modificar':
            aviso = usuario_dao.modificar(nickname, password, nombre)
            if nickname == session.get('usuario'):
                session['nombre'] = nombre
        else:
            aviso = usuario_dao.insertar(nickname, password, nombre)
        flash(aviso, 'success')
    except Exception as e:
        flash(f'Error al guardar usuario: {str(e)}', 'danger')

    return redirect(url_for('usuarios'))

@app.route('/usuarios/editar/<nickname>')
@login_required
def editar_usuario(nickname):
    try:
        lista_usuarios = usuario_dao.consultar()
        usuario_editar = usuario_dao.buscar(nickname)
        if not usuario_editar:
            flash('No se encontró el usuario solicitado.', 'warning')
            return redirect(url_for('usuarios'))
        return render_template(
            'usuarios.html',
            usuarios=lista_usuarios,
            usuario_editar=usuario_editar,
            busqueda=''
        )
    except Exception as e:
        return render_template('errorbd.html', error=str(e))

@app.route('/usuarios/eliminar/<nickname>', methods=['POST'])
@login_required
def eliminar_usuario(nickname):
    if nickname == session.get('usuario'):
        flash('No puedes eliminar tu propio usuario con sesión activa.', 'warning')
        return redirect(url_for('usuarios'))
    try:
        aviso = usuario_dao.eliminar(nickname)
        flash(aviso, 'info')
    except Exception as e:
        flash(f'Error al eliminar usuario: {str(e)}', 'danger')
    return redirect(url_for('usuarios'))

# --- FASE 7: MANEJO DE ERRORES GLOBALES ---

@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def error_interno(e):
    return render_template('errorbd.html', error=str(e)), 500

if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG', 'True').lower() == 'true')
