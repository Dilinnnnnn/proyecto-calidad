"""
Servidor HTTP simple para el frontend
Ejecutar: python servidor.py
"""
import http.server
import socketserver
import os

# Cambiar al directorio del frontend
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 8000
Handler = http.server.SimpleHTTPRequestHandler

# Configurar MIME types correctos
Handler.extensions_map['.js'] = 'application/javascript'
Handler.extensions_map['.css'] = 'text/css'

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("=" * 60)
    print("🌐 Servidor Frontend en ejecución")
    print("=" * 60)
    print(f"📍 URL: http://localhost:{PORT}")
    print(f"📂 Directorio: {os.getcwd()}")
    print("=" * 60)
    print("ℹ️  Abre http://localhost:8000 en tu navegador")
    print("ℹ️  Presiona CTRL+C para detener el servidor")
    print("=" * 60)
    httpd.serve_forever()
