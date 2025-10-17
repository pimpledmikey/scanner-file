from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
import requests
import os
from typing import Dict, Any
import hashlib



app = FastAPI(
    title="File Malware Scanner AP.i ",
    description="API para escanear archivos en busca de malware usando VirusTotal con apui key",
    version="1.0.0"
)

# Configuración de VirusTotal
# aqui  colocamos la api key que genremos en virustota
VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY", "a327508b2f0c93a75a0ae45e0397af9da46f77db83e37d97f809b980228bdc33")

VIRUSTOTAL_SCAN_URL = "https://www.virustotal.com/vtapi/v2/file/scan"

VIRUSTOTAL_REPORT_URL = "https://www.virustotal.com/vtapi/v2/file/report"

# aqui es nuestra ruta principal para dar la bienvenida
@app.get("/")


async def root():



    """Endpoint de bienvenida"""


    return {
        "message": "File Malware Scanner API",
        "version": "1.0.0",
        "endpoints": {
            "scan": "/scan - POST para subir y escanear archivos",
            "docs": "/docs - Documentación interactiva"
        }
    }

@app.post("/scan")
# aqui es la ruta para escanear los archivos q. ue subamos 

async def scan_file(file: UploadFile = File(...)) -> Dict[str, Any]:
    """
    Escanea un archivo en busca de malware usando VirusTotal
    
    Args:
        file: Archivo a escanear (maximo32 MB según límites de VirusTotal)
    
    Returns:
        Dict con los resultados del escaneo
    """
    try:
        # aqui validamos en tamaño del archivo pporque virustotal tiene un limite de 32 mb

        file_content = await file.read()
        file_size = len(file_content)
        
        if file_size > 32 * 1024 * 1024:  # 32MB
            raise HTTPException(
                status_code=413, 
                detail="Archivo demasiado grande. Máximo permitido: 32MB"
            )
        
        if file_size == 0:
            raise HTTPException(
                status_code=400, 
                detail="El archivo está vacío"
            )
        
        # Calcular hash del archivo para referencia
        file_hash = hashlib.sha256(file_content).hexdigest()
        
        # Preparar datos para VirusTotal
        files = {
            'file': (file.filename, file_content, file.content_type)
        }
        
        data = {
            'apikey': VIRUSTOTAL_API_KEY
        }
        
        # Enviar archivo a VirusTotal para escaneo
        print(f"Escaneando archivo: {file.filename} (SHA256: {file_hash})")
        


        response = requests.post(
            VIRUSTOTAL_SCAN_URL,
            files=files,
            data=data,
            timeout=60
        )
        

        if response.status_code != 200:
            raise HTTPException(

                status_code=response.status_code,
                detail=f"Error en VirusTotal API: {response.text}"
            )
        

        scan_result = response.json()
        
        # Obtener el resource ID para consultar resultados
        resource_id = scan_result.get('resource')
        
        if not resource_id:
            raise HTTPException(
                status_code=500,
                detail="No se pudo obtener el ID del escaneo"
            )
        
        # Consultar resultados  escaneo
        report_response = requests.get(

            VIRUSTOTAL_REPORT_URL,
            params={
                'apikey': VIRUSTOTAL_API_KEY,
                'resource': resource_id
            },
            timeout=30
        )
        
        if report_response.status_code != 200:


            return {
                "status": "submitted",
                "message": "Archivo enviado para escaneo. El análisis está en proceso.",
                "file_info": {
                    "filename": file.filename,
                    "size": file_size,
                    "sha256": file_hash
                },
                "scan_id": resource_id,
                "note": "Use el scan_id para consultar resultados más tarde"
            }
        
        report_data = report_response.json()
        
        # Procesar resultados para determinar si el archivo es malicioso o no 


        if report_data.get('response_code') == 1:
            # Resultados disponibles
            positives = report_data.get('positives', 0)
            total = report_data.get('total', 0)
            
            # Determinar estado de seguridad
            is_malicious = positives > 0
            threat_level = "ALTO" if positives > 5 else "MEDIO" if positives > 0 else "LIMPIO"
            
            return {
                "status": "completed",
                "file_info": {
                    "filename": file.filename,
                    "size": file_size,
                    "sha256": file_hash
                },
                "scan_results": {
                    "is_malicious": is_malicious,
                    "threat_level": threat_level,
                    "positives": positives,
                    "total_scans": total,
                    "detection_ratio": f"{positives}/{total}",
                    "scan_date": report_data.get('scan_date'),
                    "permalink": report_data.get('permalink')
                },
                "message": "Limpio" if not is_malicious else f"¡ALERTA! Detectado por {positives} motores antivirus"
            }
        else:
            # Escaneo aún en proceso
            return {
                "status": "pending",
                "message": "El escaneo está en proceso. Inténtelo de nuevo en unos momentos.",
                "file_info": {
                    "filename": file.filename,
                    "size": file_size,
                    "sha256": file_hash
                },
                "scan_id": resource_id
            }
        
            
    except requests.exceptions.RequestException as e:
        raise HTTPException(

            status_code=503,
            detail=f"Error conectando con VirusTotal: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error interno del servidor: {str(e)}"
        )

@app.get("/health")
async def health_check():
    """Verificar el estado de la API y conectividad con VirusTotal"""
    try:
        # Test  de conectividad con VirusTotal para ver si la api key es valida o no 
        test_response = requests.get(
            "https://www.virustotal.com/vtapi/v2/file/report",
            params={
                'apikey': VIRUSTOTAL_API_KEY,
                'resource': 'test'
            },
            timeout=10
        )
        


        vt_status = "connected" if test_response.status_code in [200, 400] else "error"
        
        return {


            "status": "healthy",
            "virustotal_api": vt_status,

            "api_key_configured": bool(VIRUSTOTAL_API_KEY)
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "virustotal_api": "error",
            "api_key_configured": bool(VIRUSTOTAL_API_KEY)
        }

if __name__ == "__main__":
    # el import es necesario para ejecutar la app con uvicorn que es un servidor asíncrono para aplicaciones como fastapi que uso en la mayoria de mis proyectos    
    import uvicorn
#aqui se ejecuta la app con uvicorn para que la app funcione en un servidor 
    uvicorn.run(app, host="0.0.0.0", port=8000)