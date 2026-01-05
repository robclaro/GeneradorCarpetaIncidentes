# Generador de Carpetas de Incidentes

Este script es una aplicación de escritorio construida con [Flet](https://flet.dev) para generar estructuras de carpetas estandarizadas para el reporte de incidentes.

## Características

- Interfaz gráfica moderna y fácil de usar.
- Selección de directorio base (se guarda la última selección).
- Selector de fecha (DatePicker).
- Lista desplegable para Tipos de Evento y SSEE.
- Generación automática de subcarpetas:
    1. ALERTA INICIAL
    2. INFORMES DE INVESTIGACION
    3. ANEXOS
    4. PLANES DE ACCION
- Compatible con Windows y macOS.

## Requisitos

- Python 3.7+
- Flet

## Instalación

1.  Crear un entorno virtual (opcional pero recomendado):
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Mac/Linux
    # venv\Scripts\activate  # En Windows
    ```

2.  Instalar dependencias:
    ```bash
    pip install -r requirements.txt
    ```

## Uso

Ejecutar la aplicación:

```bash
flet run main.py
```

O simplemente:

```bash
python main.py
```

1.  Seleccione el **Directorio Base** donde se creará la carpeta del incidente.
2.  Elija la **Fecha** del incidente.
3.  Seleccione el **Tipo de Evento** y el **SSEE**.
4.  Escriba una breve **Descripción** (ej: ROTURA DE ESPEJO).
5.  Haga clic en **Generar Carpeta**.

La aplicación abrirá automáticamente la carpeta creada al finalizar.
