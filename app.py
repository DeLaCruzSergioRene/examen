from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.config['SECRET_KEY'] = 'mi_llave_secreta_para_el_examen'

@app.route('/')
def formulario():
    
    return render_template('formulario.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    
    alimento = (request.form['alimento'])
    grasas = (request.form['grasas'])
    proteinas = (request.form['proteinas'])
    carbohidratos = (request.form['carbohidratos'])
    
    session['Grasas_resultado'] = grasas
    session['Proteinas_resultado'] = proteinas
    session['Carbohídratos_resultado'] = carbohidratos

    return redirect(url_for('mostrar_resultado'))


@app.route('/resultado')
def mostrar_resultado():
    alimento = session.get('alimento')
    grasas = session.get('grasas')
    proteinas = session.get('proteinas')
    carbohidratos = session.get('carbohidratos')

    return render_template('resultado.html')

if __name__ == '__main__':
    app.run(debug=True)