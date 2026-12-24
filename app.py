#!/usr/bin/env python3
"""
Aplicación web completa - Servidor 24/7 Gratuito
"""
from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Tu Servidor 24/7</title>
        <style>
            body { font-family: monospace; background: #1a1a2e; color: #00d9ff; padding: 20px; }
            .container { max-width: 800px; margin: 0 auto; }
            h1 { color: #00ff88; }
            .status { background: #16213e; padding: 15px; border-radius: 10px; margin: 10px 0; }
            code { background: #0f3460; padding: 5px 10px; border-radius: 5px; }
            .green { color: #00ff88; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🖥️ Servidor en La Nube - 24/7 Gratuito</h1>
            <div class="status">
                <h2>📊 Estado: <span class="green">🟢 EN LÍNEA</span></h2>
                <p>⏰ Timestamp: ''' + datetime.datetime.now().isoformat() + '''</p>
            </div>
            <div class="status">
                <h2>💻 Recursos</h2>
                <p>RAM: <strong>4 GB</strong> | CPU: <strong>2 núcleos</strong> | Almacenamiento: <strong>30 GB SSD</strong></p>
            </div>
            <div class="status">
                <h2>🌐 Endpoints Disponibles</h2>
                <p><code>GET /</code> → Esta página</p>
                <p><code>GET /health</code> → Verificar salud</p>
                <p><code>GET /processes</code> → Ver procesos</p>
                <p><code>GET /run/&lt;comando&gt;</code> → Ejecutar comandos</p>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/health')
def health():
    return {"status": "healthy", "server": "up", "timestamp": datetime.datetime.now().isoformat()}

if __name__ == '__main__':
    print("🚀 Servidor iniciando en puerto 8080...")
    print("🌐 Accede a: http://localhost:8080")
    app.run(host='0.0.0.0', port=8080, debug=False)