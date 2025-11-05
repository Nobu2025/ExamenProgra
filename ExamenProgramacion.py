"""


Examen Unidad III
Autor: [Tu Nombre]
Fecha: [Fecha Actual]

Descripción:
Objetivo del examen
Desarrollar una API básica con Flask que permita:

Crear un diccionario de dispositivos de red.
Agregar nuevos dispositivos.
Modificar dispositivos existentes.
Mostrar un listado de todos los dispositivos en formato HTML,
donde cada dispositivo se muestre en una <table> con nombre,
descripción y características

Ejemplo:
   
<table>
        <thead>
            <tr>id</tr>
        </thead>

        <tbody>
            <tr>router01</tr>
        </tbody>
</table>
       
Requisitos técnicos

Usar Flask.
Usar un diccionario como estructura principal de almacenamiento.
Implementar al menos tres rutas:

GET /dispositivos_html: muestra todos los dispositivos en HTML.
POST /dispositivos: agrega un nuevo dispositivo.
PUT /dispositivos/<id>: modifica un dispositivo existente.

Ejemplo del Diccionario de dispositivos: (Estos dispositivos no deben estar almecenas en el archivo, necesitas ser agregados usando postman)
{
  "id": "router01",
  "nombre": "Router Principal",
  "descripcion": "Router de borde para salida a Internet",
  "ip": "192.168.1.1",
  "mac": "00:1A:2B:3C:4D:5E",
  "ubicacion": "Sala de servidores",
  "tipo": "Router",
  "otros": ""
}
"""
"""
Recuerda tener al menos 3 commits en tu repositorio.

Para puntos extra
Puedes ocupar css para añadir puntos a tu examen, perzonalizalo con estilos como el siguiente:
<style>
    .dispositivo {
        border: 1px solid #ccc;
        padding: 10px;
        margin: 10px;
    }
</style>
También puedes añadir más css de la forma en la que prefieras.

Puntos extra para añador formula en el cmapo de otros
la formula es la siguente:

último octeto de la IP * 3 + longitud del nombre del dispositivo + ":" + nombre (Cambiando los espacios por _)
"""
"""
from flask import Flask, jsonify, render_template_string, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET'])
def test():
   return "Hola mundo"
   
if __name__ == '__main__':
    app.run(debug=True)
"""

from flask import Flask,jsonify,render_template_string,request,redirect,url_for
app = Flask(__name__)
dispositivos={}

@app.route ('/')
def inicio():
    return "aqui no hay nah ponga http://127.0.0.1:5000/dispositivos_html para ver algo"


@app.route('/dispositivos_html', methods=["GET"])
def mods_dispositivos():
    if not dispositivos:
        return "<h1>sin dispositivos</h1>"
    
    
    html="<h1>Dispositivos de red </h1>"
    
    

    for d in dispositivos.values():
        html += f"""
    <table border="1">
         <tbody>
            <tr><td>id</td><td>{d['id']}</td></tr>
            <tr><td>nombre</td><td>{d['nombre']}</td></tr>
            <tr><td>descripcion</td><td>{d['descripcion']}</td></tr>
            <tr><td>ip</td><td>{d['ip']}</td></tr>
            <tr><td>mac</td><td>{d['mac']}</td></tr>
            <tr><td>ubicacion</td><td>{d['ubicacion']}</td></tr>
            <tr><td>tipo</td><td>{d['tipo']}</td></tr>
            <tr><td>otros</td><td>{d['otros']}</td></tr>
        </tbody>
    </table>
"""
        return render_template_string(html)

    


if __name__ == '__main__':
    app.run(debug=True)