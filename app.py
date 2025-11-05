"""
Examen Unidad III
Autor: [Mario Eduardo Pacheco Hernández]
Fecha: [5/11/2025]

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
from flask import Flask, request, jsonify, render_template_string


app = Flask(__name__)



dispositivos = {}


# Mostrar los dispositivos
@app.route('/dispositivos_html', methods=['GET'])
def mostrar_dispositivos_html():
    html = """
        <html>
    <head>
        <title>Listado de Dispositivos</title>
        <style>
            table {
                border-collapse: collapse;
                width: 100%;
                background: yellow;
                font-family: cursive;
            }
            th, td {
                border: 2px solid #000000;
                padding: 8px;
                text-align: left;
            }
            th {
                background-color: orange;
            }
        </style>
    </head>
    <body>
        <center><h1>Diccionario de dispositivos</h1></center>

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Nombre</th>
                    <th>Descripción</th>
                    <th>IP</th>
                    <th>MAC</th>
                    <th>Ubicación</th>
                    <th>Tipo</th>
                    <th>Otros</th>
                </tr>
            </thead>
            <tbody>
                {% for d in dispositivos.values() %}
                <tr>
                    <td>{{ d.id }}</td>
                    <td>{{ d.nombre }}</td>
                    <td>{{ d.descripcion }}</td>
                    <td>{{ d.ip }}</td>
                    <td>{{ d.mac }}</td>
                    <td>{{ d.ubicacion }}</td>
                    <td>{{ d.tipo }}</td>
                    <td>{{ d.otros }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>

    </body>
</html>

    """
    return render_template_string(html, dispositivos=dispositivos)


@app.route('/dispositivos', methods=['POST'])
def agregar_dispositivo():
    data = request.get_json()
    if not data or "id" not in data:
        return jsonify({"error": "Faltan datos o ID"}), 400


    dispositivos[data["id"]] = data
    return jsonify({"mensaje": "Dispositivo agregado", "dispositivo": data}), 201



@app.route('/dispositivos/<id>', methods=['PUT'])
def modificar_dispositivo(id):
    if id not in dispositivos:
        return jsonify({"error": "Dispositivo no encontrado"}), 404


    data = request.get_json()
    for clave, valor in data.items():
        dispositivos[id][clave] = valor


    return jsonify({"mensaje": "Dispositivo modificado", "dispositivo": dispositivos[id]}), 200



@app.route('/', methods=['GET'])
def test():
    return "API funcionando correctamente"





if __name__ == '__main__':
    app.run(debug=True)