#!/usr/bin/env python3
"""
Script de prueba para verificar que la API funciona correctamente y responde como se espeera en dado caso continuar con las prubeas 
"""

import requests
import json



def test_api():


    base_url = "http://localhost:8001"
    
    print("🧪 Probando API de Malware Scanner...")
    
    # Test 1: Endpoint principal pa
        
    print("\n1. Probando endpoint principal (/)")
    try:



        response = requests.get(f"{base_url}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"   Error: {e}")
    


    # Test 2: Health chec
    print("\n2. Probando health check (/health)")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n3. Creando archivo de prueba......")


    test_content = "Este es un archivo de prueba para el scanner de malware.\nNo contiene virus."
    with open("test_file.txt", "w") as f:
        f.write(test_content)
    print("   Archivo 'test_file.txt' creado")
    



    print("\n4. Escaneando archivo de prueba (/scan)")
    try:
        with open("test_file.txt", "rb") as f:

            files = {"file": ("test_file.txt", f, "text/plain")}

            response = requests.post(f"{base_url}/scan", files=files)
        
        print(f"   Status: {response.status_code}")

        print(f"   Response: {json.dumps(response.json(), indent=2)}")
        
    except Exception as e:

        print(f"   Error: {e}")
    
    print("\n✅ Tests completados!")




    print("\nPara más pruebas, visita: http://localhost:8001/docs")


if __name__ == "__main__":

    test_api()

