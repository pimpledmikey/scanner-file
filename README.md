# File Malware Scanner API

Desarrrollo para test 
##  Caracterissticas

- **API REST con FastAPI**: Endpoint simple y eficiente para subir archivos

- **Integración con VirusTotal**: Escaneo automático de malware usando múltiples motores antivirus

- **Containerizada con Docker**: Fácil despliegue y ejecución

- **Documentación interactiva**: Swagger UI incluido para mejor revisiones 

- **Manejo de errores robusto**: Validaciones de tamaño, formato y conectividad

## Requisito Previos

- Docker instalado
- Docker Compos
- Clave API de VirusTotal 

## Instalación y Ejecución seguir las indicaciones 

### Opción 1: Con Docker Compose

```bash
# Clonar el repositorio
git clone 
#entar al repo o carpeta
cd Scanner Challenge

# Construir y ejecutar con docker-compose para cosntruir

docker-compose up --build

# Para ejecutar en segundo plano
docker-compose up -d --build
```
### Opción 2: Con Docker directo es otra opcion

```bash
# Construir la imagen
docker build -t malware-scanner .

# Ejecutar el contenedor se dejo el 81 por posble uso qdel 80
docker run -d -p 8001:8001 \
  -e VIRUSTOTAL_API_KEY=a327508b2f0c93a75a0ae45e0397af9da46f77db83e37d97f809b980228bdc33 \
  --name malware-scanner \
  malware-scanner
```

### Opción 3: Desarrollo local comandos si tienes py

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar variable de entorno
export VIRUSTOTAL_API_KEY=a327508b2f0c93a75a0ae45e0397af9da46f77db83e37d97f809b980228bdc33

# Ejecutar aplicación

python app.py
```

## Uso de la API y funcionamineto

### Endpoints Disponibles

#### 1. Página Principal
```
GET http://localhost:8001/
```
Muestra información básica de la API.

#### 2. Escanear Archivo
```
POST http://localhost:8001/scan
```
Sube y escanea un archivo en busca de malware.

**Parámetros:**
- `file`: Archivo a escanear (multipart/form-data)

**Límites:**
- Tamaño máximo: 32MbB 
- Formatos: Todos los tipos de archivo

#### 3. Health Check 
```
GET http://localhost:8001/health
```
Verifica el estado de la API y conectividad

#### 4. Documentación Interactiva
```
GET http://localhost:8001/docs
```
Swagger UI para probar la API interactivamente.

### Ejemplos de Uso

#### Con curl:
```bash

# Escanear un archivo otra peticion para realziarla mas rapido 


curl -X POST "http://localhost:8001/scan" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@/ruta/a/tu/archivo.pdf"

# Verificar estado de la API si esta corriendo 
curl -X GET "http://localhost:8001/health"
```

#### Con Python requests:
```python
import requests

# Escanear archivo pdf 
with open('archivo.pdf', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8001/scan', files=files)
    print(response.json())
```

### Respuestas de la API que regresa

#### Archivo Limpio:
```json
{
  "status": "completed",
  "file_info": {
    "filename": "documento.pdf",
    "size": 1024,
    "sha256": "abc123..."
  },
  "scan_results": {
    "is_malicious": false,
    "threat_level": "LIMPIO",
    "positives": 0,
    "total_scans": 50,
    "detection_ratio": "0/50"
  },
  "message": "Limpio"
}
```

#### Archivo Malicioso:
```json
{
  "status": "completed",
  "file_info": {
    "filename": "malware.exe",
    "size": 2048,
    "sha256": "def456..."
  },
  "scan_results": {
    "is_malicious": true,
    "threat_level": "ALTO",
    "positives": 15,
    "total_scans": 50,
    "detection_ratio": "15/50"
  },
  "message": "¡ALERTA! Detectado por 15 motores antivirus"
}
```

##  Configuración

### Variables de Entorno

Variable 
 Descripción 
 Requerida 
 Valor por Defecto 

`VIRUSTOTAL_API_KEY` 
 Clave API de VirusTotal

### Configuración de Docker

El contenedor:
- Expone el puerto 8001
- Ejecuta con usuario no-root por seguridad
- Incluye health check para monitoreo
- Reinicia automáticamente si falla


### Arquitectura
- **FastAPI**: Framework web moderno y rápido


- **Uvicorn**: Servidor ASGI de alto rendimiento

- **Requests**: Cliente HTTP para VirusTotal API

- **Docker**: Containerización para portabilidad

### Flujo de Trabajo
1. Usuario sube archivo vía POST /scan
2. API valida tamaño y formato
3. Archivo se envía a VirusTotal para escaneo
4. API consulta resultados del escaneo
5. Respuesta estructurada al usuario

## Testing

### Probar la API

1. Accede a http://localhost:8001/docs 


2. Usa la interfaz Swagger para probar endpoints para revison mas rapida 

3. Sube archivos de prueba de diferentes tipos




y eso Seria todo geracias 