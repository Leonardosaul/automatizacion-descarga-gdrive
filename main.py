import os
import io
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

# Permisos requeridos para leer y descargar de Drive
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

def autenticar_drive():
    creds = None
    # El archivo token.json almacena los tokens de acceso del usuario
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return build('drive', 'v3', credentials=creds)

def descargar_recursivo(service, folder_id, ruta_local):
    os.makedirs(ruta_local, exist_ok=True)
    
    query = f"'{folder_id}' in parents and trashed = false"
    results = service.files().list(
        q=query, pageSize=1000,
        fields="files(id, name, mimeType)").execute()
    items = results.get('files', [])

    for item in items:
        file_id = item['id']
        file_name = item['name']
        mime_type = item['mimeType']
        
        # Limpiar nombres de archivos para evitar errores en Windows
        file_name = "".join([c for c in file_name if c.isalpha() or c.isdigit() or c in ' .-_']).rstrip()
        if not file_name:
            file_name = "archivo_sin_nombre"

        # Detectar si es un acceso directo
        if mime_type == 'application/vnd.google-apps.shortcut':
            ruta_completa = os.path.join(ruta_local, file_name)
            print(f"No se puede descargar (es un acceso directo) - Ruta: {ruta_completa}")
            continue

        if mime_type == 'application/vnd.google-apps.folder':
            # Es una subcarpeta
            nueva_ruta = os.path.join(ruta_local, file_name)
            descargar_recursivo(service, file_id, nueva_ruta)
            
        elif mime_type.startswith('application/vnd.google-apps.'):
            # Es un archivo nativo de Google (Docs, Sheets, etc.)
            print(f"Exportando documento de Google: {file_name}...")
            archivo_destino = os.path.join(ruta_local, file_name + ".pdf")
            
            if os.path.exists(archivo_destino):
                print(f"Ya existe: {file_name}.pdf")
                continue

            try:
                request = service.files().export_media(fileId=file_id, mimeType='application/pdf')
                fh = io.FileIO(archivo_destino, 'wb')
                downloader = MediaIoBaseDownload(fh, request)
                done = False
                while not done:
                    status, done = downloader.next_chunk()
            except Exception as e:
                print(f"No se pudo exportar {file_name}: {e}")
        else:
            # Archivo normal (PDFs, imágenes, etc.)
            archivo_destino = os.path.join(ruta_local, file_name)
            if os.path.exists(archivo_destino):
                print(f"Ya existe: {file_name}")
                continue
                
            print(f"Descargando: {file_name}...")
            try:
                request = service.files().get_media(fileId=file_id)
                fh = io.FileIO(archivo_destino, 'wb')
                downloader = MediaIoBaseDownload(fh, request)
                done = False
                while not done:
                    status, done = downloader.next_chunk()
            except Exception as e:
                print(f"Error descargando {file_name}: {e}") 

if __name__ == '__main__':
    # ID de tu carpeta principal de Google Drive
    FOLDER_ID_PRINCIPAL = "XXXXXXXXXXXXXXXXXXXXX"
    
    # Ruta de destino en tu disco externo
    RUTA_DESTINO_LOCAL = "XXXXXXXXXXXXXXXXXXXXXXXXXX"
    
    print("Conectando con la API oficial de Google Drive...")
    service = autenticar_drive()
    
    print("Iniciando descarga estructurada...")
    descargar_recursivo(service, FOLDER_ID_PRINCIPAL, RUTA_DESTINO_LOCAL)
    print("¡Descarga corporativa completada con éxito!")