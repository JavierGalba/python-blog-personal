from flask import Flask, render_template, request
import datetime
from pymongo import MongoClient
import os
from dotenv import load_dotenv

def crear_app():
    app = Flask(__name__)
    client = MongoClient(os.getenv('MONGODB_URI'))
    app.db = client.BlogPersonal

    @app.route('/', methods=['GET', 'POST'])
    def home():
        if request.method == 'POST':
            titulo = request.form['tit']
            contenido_entrante = request.form['content']
            fecha_formato = datetime.datetime.now().strftime('%d/%m/%Y')

            parametros = {
                'titulo': titulo,
                'contenido': contenido_entrante,
                'fecha_formato': fecha_formato
            }
            app.db.contenido.insert_one(parametros)

        # ¡LA CLAVE ESTÁ AQUÍ!
        # Consultamos a MongoDB cada vez que alguien entra o recarga la página
        entradas = [entrada for entrada in app.db.contenido.find({})]

        return render_template('index.html', entradas=entradas)

    return app

if __name__ == '__main__':
    app = crear_app()
    app.run(debug=True)