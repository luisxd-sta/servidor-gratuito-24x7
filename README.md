# 🖥️ Servidor Gratuito 24/7

## 🚀 Bienvenido a tu servidor en la nube gratuito

Este es tu **equipo computador** 24/7 usando GitHub Codespaces - completamente gratuito.

## 📋 Recursos Gratuitos

| Componente | Estado |
|------------|--------|
| **Sistema operativo** | Ubuntu 22.04 LTS |
| **Python** | 3.11 |
| **Web Server** | Flask + Gunicorn |
| **RAM** | 4 GB |
| **CPU** | 2 núcleos |
| **Almacenamiento** | 30 GB SSD |

## ⚡ Inicio Rápido

```bash
# 1. Abrir Codespaces desde GitHub
# 2. Copiar y ejecutar en terminal:

chmod +x setup.sh
./setup.sh
python3 app.py &

# 3. Ver tu servidor en: http://localhost:8080
```

## 🌐 Endpoints Disponibles

| Endpoint | Descripción |
|----------|-------------|
| `/` | Interfaz web principal |
| `/health` | Verificar estado del servidor |
| `/processes` | Ver procesos del sistema |

## 📊 Uso

```bash
# Ver estado del servidor
curl http://localhost:8080/health
```

## ⚠️ Límite Importante

**GitHub Codespaces tiene estas restricciones:**
- **120 horas/mes** gratis
- Se reinicia después de 90 min inactividad
- Reconoectar cada 12-24 horas mantiene activo

## 🔧 Configuración del servidor

```bash
pip3 install -r requirements.txt
python3 server.py &
```

## 📞 Soporte

Este servidor está configurado para funcionar 24/7 como parte del **GitHub Free Tier**.