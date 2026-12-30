#!/usr/bin/env python3
"""
Servidor 24/7 Gratuito en GitHub Codespaces
"""
from flask import Flask, jsonify
import subprocess
import datetime
import socket

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "🟢 En línea",
        "server": "Tu servidor-gratis",
        "platform": "GitHub Codespaces 24/7",
        "timestamp": datetime.datetime.now().isoformat(),
        "memory": "4 GB RAM",
        "cpu_cores": 2,
        "ip": socket.gethostbyname(socket.gethostname())
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "uptime": True})

@app.route('/run/<path:cmd>')
def run_command(cmd):
    """Ejecutar comandos (¡cuidado! Usar solo para prueba)"""
    allowed = ['ls', 'pwd', 'whoami', 'date', 'df', 'free', 'uptime', 'hostname']
    cmd_base = cmd.split(',')[0] if ',' in cmd else cmd

    if cmd_base in allowed:
        try:
            result = subprocess.getoutput(cmd)
            return jsonify({"command": cmd, "result": result})
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    return jsonify({"error": "Comando no permitido"}), 403

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 8080))
    print(f"🚀 Servidor iniciando en puerto {port}...")
    print(f"🌐 Accede a: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False, threaded=True)