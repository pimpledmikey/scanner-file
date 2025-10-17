# Usar Python 3.11 slim como base
FROM python:3.11-slim

# Establecer directorio de trabajo

WORKDIR /app

# Copiar archivos de dependencias 
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY app.py .

# Exponer el puerto 80001 o el que uses en FastAP
EXPOSE 8001

# Crear un usuario no-root por seguridad esto es porque es buena practica de seguridad


RUN groupadd -r appuser && useradd -r -g appuser appuser
RUN chown -R appuser:appuser /app
USER appuser

# Comando para ejecutar la aplicación
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8001"]