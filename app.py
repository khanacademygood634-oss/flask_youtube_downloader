from flask import Flask, render_template, request, jsonify
import yt_dlp
import os
import platform
from pathlib import Path

app = Flask(__name__)

def obtener_carpeta_descargas():
    sistema = platform.system()
    if sistema == "Windows":
        return str(Path.home() / "Downloads")
    elif sistema == "Darwin":  # macOS
        return str(Path.home() / "Downloads")
    else:  # Linux
        return str(Path.home() / "Descargas")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/descargar', methods=['POST'])
def descargar():
    data = request.get_json()
    url = data.get("url")

    if not url or "youtube.com" not in url:
        return jsonify({"error": "Enlace no válido"}), 400

    carpeta_descargas = obtener_carpeta_descargas()
    nombre_archivo = os.path.join(carpeta_descargas, "%(title)s.%(ext)s")

    opciones = {
        'format': 'bestaudio/best',
        'outtmpl': nombre_archivo,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(opciones) as ydl:
            ydl.download([url])
        return jsonify({"mensaje": "Descarga completada correctamente ✅"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
