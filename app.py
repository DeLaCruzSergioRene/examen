from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.config['SECRET_KEY'] = 'mi_llave_secreta_para_el_examen'

alimentos_clasificados = []

@app.route('/')
def formulario():
    return render_template('formulario.html', alimentos=alimentos_clasificados)

@app.route('/calcular', methods=['POST'])
def calcular():
    alimento = request.form['alimento']
    grasas = float(request.form['grasas'])
    proteinas = float(request.form['proteinas'])
    carbohidratos = float(request.form['carbohidratos'])

    calorias_grasas = grasas * 9
    calorias_proteinas = proteinas * 4
    calorias_carbohidratos = carbohidratos * 4
    calorias_totales = calorias_grasas + calorias_proteinas + calorias_carbohidratos

    alimentos_clasificados.append({
        'alimento': alimento,
        'grasas': grasas,
        'proteinas': proteinas,
        'carbohidratos': carbohidratos,
        'calorias_totales': calorias_totales
    })

    session['alimento'] = alimento
    session['grasas'] = grasas
    session['proteinas'] = proteinas
    session['carbohidratos'] = carbohidratos
    session['calorias_grasas'] = calorias_grasas
    session['calorias_proteinas'] = calorias_proteinas
    session['calorias_carbohidratos'] = calorias_carbohidratos
    session['calorias_totales'] = calorias_totales

    return redirect(url_for('resultado'))

@app.route('/resultado')
def resultado():
    alimento = session.get('alimento', '')
    calorias_grasas = session.get('calorias_grasas', 0)
    calorias_proteinas = session.get('calorias_proteinas', 0)
    calorias_carbohidratos = session.get('calorias_carbohidratos', 0)
    calorias_totales = session.get('calorias_totales', 0)

    return render_template('resultado.html', alimento=alimento, calorias_grasas=calorias_grasas, calorias_proteinas=calorias_proteinas, calorias_carbohidratos=calorias_carbohidratos, calorias_totales=calorias_totales)
if __name__ == '__main__':
    app.run(debug=True)
