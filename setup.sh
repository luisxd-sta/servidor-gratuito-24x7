#!/bin/bash
echo "🚀 Instalando servidor gratuito 24/7..."
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip nginx curl htop iproute2
pip3 install -r requirements.txt
echo "✅ Instalación completada!"
echo "🌐 Servidor disponible en puerto 8080"
echo ""
echo "Para iniciar: python3 server.py &"
echo "Para ver: http://localhost:8080"