# Conversion de imágenes

## Descripción
- El projecto es un programa de Python que procesa imagenes dados de forma automática.
- La progranma toma imágenes de una carpeta con el intención a convertir el original(después de cambiar su tamaño a 800x800px) a: una copia en escala de gris, un segundo copia con texto de firma y una copia final marcado con un logo seleccionado.
- Al finalizar los conversiones, la programa toma los imágenes convertidos, junto con el original, y genera un catálogo organizado en formato PDF.

## Como usarlo
- Primero ponga en el terminal: **pip install pillow** y **pip install weasyprint**.
- Agregue sus imagenes seleccionados *JPG, JPEG, PNG* al carpeta nombrado: **galeria**.
- Agregue su logo seleccionado y dale el nombre: **logo.jpg** al ponerlor en la misma carpeta a lo anterior.
- Corre la programa en **main.py**.