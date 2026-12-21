from PIL import Image, ImageDraw, ImageFont
import os
from weasyprint import HTML

os.makedirs("procesada", exist_ok=True)

Galeria = [Image.open(os.path.join("procesada", imagen))
    for imagen in os.listdir("galeria") 
    if imagen.endswith((".png", ".jpg", ".jpeg"))]

Galeria_Noir = []
for imagen in Galeria:
    noir = imagen.resize((800, 800)).convert("L")
    Galeria_Noir.append(noir)

def signing(imagen, texto_de_firma):
    imagen = imagen.convert("RGBA")

    fuente = ImageFont.load_default()

    imagen_logo = Image.open("logo.jpg").convert("RGBA")
    imagen_logo = imagen_logo.resize((140, 140))

    imagen.paste(imagen_logo, (0, imagen.size[1] - 180), imagen_logo)

    Dibujo = ImageDraw.Draw(imagen)
    Dibujo.text((25, 10), texto_de_firma, fill="white", font=fuente)

    return imagen

Metadata = []

Galeria_Noir_Firmada = []
for imagen in Galeria_Noir:
    firmada = signing(imagen, "Galeria_Firmada")
    Galeria_Noir_Firmada.append(firmada)

for archivo in os.listdir("galeria"):
    if archivo.lower().endswith((".png", ".jpg", ".jpeg")):

        ruta = os.path.join("galeria", archivo)

        with Image.open(ruta) as original:

            ancho_original = original.width
            alto_original = original.height
            formato = original.format

            noir = original.resize((800, 800)).convert("L")
            firmada = signing(noir, "Galeria_Firmada")

            salida = os.path.join("procesada", archivo)
            firmada.save(salida)

            Metadata.append({
                "nombre": archivo,
                "formato": formato,
                "ancho": ancho_original,
                "alto": alto_original,
                "estado": "Procesada"})

filas = ""

for img in Metadata:
    filas += f"""<tr>
                    <td>{img['nombre']}</td>
                    <td>{img['formato']}</td>
                    <td>{img['ancho']}</td>
                    <td>{img['alto']}</td>
                    <td>{img['estado']}</td>
                </tr>"""

html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
    body {{font-family: Arial, sans-serif;
        margin: 30px;}}

    h1 {{text-align: center;}}

    table {{width: 100%;
        border-collapse: collapse;}}

    th, td {{border: 1px solid black; padding: 8px; text-align: center;}}

    th {{background-color: #dddddd;}}
    </style>
    </head>
    <body>

    <h1>Catálogo de Imágenes</h1>

    <table>
        <thead>
            <tr>
                <th>Nombre del archivo original</th>
                <th>Formato de la imagen</th>
                <th>Ancho original</th>
                <th>Alto original</th>
                <th>Estado</th>
            </tr>
        </thead>
        <tbody>
            {filas}
        </tbody>
    </table>

    </body>
    </html>
"""

HTML(string=html).write_pdf("catalogo_imagenes.pdf")

print("Procesada")