# Automatización de Descargas de Google Drive

Script en Python para respaldar y descargar de forma recursiva carpetas completas desde Google Drive. El sistema preserva la estructura de directorios, maneja accesos directos, exporta documentos nativos de Google a formato PDF y evita descargas redundantes si los archivos ya existen localmente.

## Prerrequisitos

* Tener instalado **Python 3.8 o superior**.

* Una cuenta de Google con acceso a Google Cloud Console.

## Paso 1: Configurar la API de Google Drive en Google Cloud

Para que el script pueda conectarse a tu cuenta de Google Drive, debes crear unas credenciales de OAuth 2.0:

 1. Ve a la [Consola de Google Cloud](https://console.cloud.google.com/?utm_source=gemini).

 2. Crea un **nuevo proyecto** (o selecciona uno existente).

 3. En el menú de navegación, ve a **APIs y Servicios** > **Biblioteca**.

 4. Busca **Google Drive API** y haz clic en **Habilitar**.

 5. Ve a **Pantalla de consentimiento de OAuth**:

    * Selecciona el tipo de usuario **Externo** (o Interno si usas Google Workspace) y dale a *Crear*.

    * Llena los datos obligatorios (Nombre de la aplicación, correo de asistencia y correo del desarrollador).

    * En la sección de **Usuarios de prueba**, añade tu propia cuenta de correo de Google que vas a utilizar para sincronizar las carpetas.

    * Guarda y continúa.

 6. Ve a la sección **Credenciales** (en el menú izquierdo) y haz clic arriba en **Crear credenciales** > **ID de cliente de OAuth**.

 7. En "Tipo de aplicación", selecciona **Aplicación de escritorio**.

 8. Dale un nombre a tu cliente y haz clic en **Crear**.

 9. Descarga el archivo JSON de credenciales haciendo clic en el botón de descarga (icono de flecha hacia abajo).

10. Renombra ese archivo descargado exactamente como **`credentials.json`** y colócalo en la raíz de la carpeta del proyecto (al mismo nivel que `main.py`).

## Paso 2: Crear y Activar el Entorno Virtual (`venv`)

Abre tu terminal (consola) en la carpeta raíz del proyecto y ejecuta los siguientes comandos:

### En Windows (PowerShell o CMD):

```
python -m venv venv
```

## Paso 3: Instalar las Dependencias (`requirements.txt`)

Una vez que tengas el entorno virtual activado (verás que el nombre `(venv)` aparece al inicio de tu línea de comandos), instala las librerías necesarias con:

```
pip install -r requirements.txt

```

*(Nota: Asegúrate de que tu archivo `requirements.txt` incluya las librerías oficiales de Google: `google-api-python-client`, `google-auth-oauthlib` y `google-auth-httplib2`).*

## Paso 4: Configurar y Ejecutar el Script

1. Abre el archivo **`main.py`**.

2. Reemplaza las variables al final del archivo con tus datos reales:

   * `FOLDER_ID_PRINCIPAL`: El ID de la carpeta de Google Drive que deseas descargar (lo puedes copiar de la URL de la carpeta en el navegador).

   * `RUTA_DESTINO_LOCAL`: La ruta de la carpeta en tu disco local o externo donde se guardarán los archivos.

3. Ejecuta el script:

```
python main.py

```

* **Nota de autenticación:** La primera vez que ejecutes el script, se abrirá automáticamente tu navegador web pidiéndote permiso para acceder a tu cuenta de Google. Al aceptar, se generará de forma automática el archivo **`token.json`** en tu proyecto para que las siguientes ejecuciones sean automáticas sin volver a iniciar sesión.