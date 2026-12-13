from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)
app.secret_key = 'clave_temporal_fase1'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/servicios')
def servicios():
    return render_template('servicios.html')

@app.route('/contactos')
def contactos():
    return render_template('contactos.html')

@app.route('/productos')
def productos():
    return render_template('productos.html')

# Rutas temporales para probar base.html en Fase 1
@app.route('/login')
def login():
    return redirect(url_for('index'))

@app.route('/logout')
def logout():
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)