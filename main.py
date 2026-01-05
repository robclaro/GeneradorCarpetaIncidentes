import flet as ft
import os
import json
import datetime
import sys
import subprocess
from pathlib import Path

# Constants
EVENT_TYPES = [
    "LTI",
    "RWI",
    "MTI",
    "FAI",
    "DP"
]

SSEE_LIST = [
    "ATCW", "BRADJUR", "CCECC TRUCK SHOP", "CCECC VIA TICONA", "CCONTAHUIRE",
    "CCR", "CHUICUNI", "CORHUAN", "COYLLOR", "CUMBRA", "CWE CELDAS",
    "CWE FASE II", "CWE SALA ELECTRICA", "CWE T6", "FYR", "GGM", "HANNA",
    "HC AYLLU", "HYP", "IBERSA", "JADMY", "JHV", "LCE", "LGO", "MELSAR",
    "MOTA", "MyC MONTAJES", "PAKIM", "PROCONS", "PUMAMARCA", "SEINCO",
    "SIVANA", "TRANSTOTORA"
]

CONFIG_FILE = "config.json"
DEFAULT_SUBFOLDERS = [
    "1. ALERTA INICIAL",
    "2. INFORMES DE INVESTIGACION",
    "3. ANEXOS",
    "4. PLANES DE ACCION"
]


def load_config():
    config = {}
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
        except:
            pass
    
    # Ensure ssee_list exists in config, default to constant if not
    if "ssee_list" not in config:
        config["ssee_list"] = SSEE_LIST
    
    return config

def save_config(config):
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f)

def main(page: ft.Page):
    page.title = "Generador de Carpetas de Incidentes"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 600
    page.window.height = 700
    page.window.icon = "icon.png"
    page.padding = 20

    # Set Locale to Spanish
    page.locale_configuration = ft.LocaleConfiguration(
        supported_locales=[ft.Locale("es", "ES")],
        current_locale=ft.Locale("es", "ES")
    )

    # Load config
    config = load_config()
    current_dir = config.get("last_directory", os.path.expanduser("~"))
    current_ssee_list = config.get("ssee_list", SSEE_LIST)
    current_ssee_list.sort()

    # UI Components
    
    # 1. Directory Selection
    txt_directory = ft.TextField(
        value=current_dir,
        label="Directorio Base",
        read_only=True,
        expand=True
    )

    def select_directory(e):
        path = ""
        if sys.platform == "darwin":
            # macOS: Use AppleScript (osascript) to avoid Tkinter dependency issues
            try:
                script = 'POSIX path of (choose folder with prompt "Select Base Directory")'
                # Run osascript
                result = subprocess.check_output(['osascript', '-e', script], text=True)
                path = result.strip()
            except subprocess.CalledProcessError:
                # User cancelled
                return
            except Exception as ex:
                print(f"Error picking folder on Mac: {ex}")
                return
        else:
            # Windows/Linux: Try Tkinter (usually available)
            try:
                import tkinter as tk
                from tkinter import filedialog
                
                root = tk.Tk()
                root.withdraw()
                root.attributes('-topmost', True)
                path = filedialog.askdirectory(initialdir=txt_directory.value, title="Seleccionar Carpeta Base")
                root.destroy()
            except ImportError:
                # Fallback or error if Tkinter is completely missing on Windows (rare)
                print("Tkinter not installed.")
                return

        if path:
            txt_directory.value = path
            config["last_directory"] = path
            save_config(config)
            page.update()

    btn_directory = ft.IconButton(
        icon=ft.Icons.FOLDER_OPEN,
        on_click=select_directory,
        tooltip="Seleccionar carpeta"
    )

    # 2. Date Selection
    def change_date(e):
        txt_date.value = date_picker.value.strftime("%Y%m%d")
        page.update()

    def open_date_picker(e):
        date_picker.open = True
        page.update()

    date_picker = ft.DatePicker(
        on_change=change_date,
        first_date=datetime.datetime(2020, 1, 1),
        last_date=datetime.datetime(2030, 12, 31),
        confirm_text="Seleccionar",
        cancel_text="Cancelar",
        help_text="Seleccione fecha del incidente"
    )
    page.overlay.append(date_picker)

    txt_date = ft.TextField(
        value=datetime.datetime.now().strftime("%Y%m%d"),
        label="Fecha (YYYYMMDD)",
        width=150,
        read_only=True
    )

    btn_date = ft.IconButton(
        icon=ft.Icons.CALENDAR_TODAY,
        on_click=open_date_picker,
        tooltip="Seleccionar fecha"
    )

    # 3. Event Type
    dd_event_type = ft.Dropdown(
        label="Tipo de Evento",
        options=[ft.dropdown.Option(t) for t in EVENT_TYPES],
        width=200
    )

    # 4. SSEE Logic - Refactored to be persistent
    
    # Define Dropdown first so we can reference it
    dd_ssee = ft.Dropdown(
        label="SSEE",
        options=[ft.dropdown.Option(s) for s in current_ssee_list],
        expand=True,
    )

    # Dialog Input
    txt_new_ssee = ft.TextField(label="Nombre SSEE", autofocus=True)

    def close_add_ssee(e):
        dlg_add_ssee.open = False
        page.update()

    def save_new_ssee(e):
        new_ssee = txt_new_ssee.value.strip().upper()
        if new_ssee:
            if new_ssee not in current_ssee_list:
                current_ssee_list.append(new_ssee)
                current_ssee_list.sort()
                
                # Update config
                config["ssee_list"] = current_ssee_list
                save_config(config)
                
                # Update dropdown options
                dd_ssee.options = [ft.dropdown.Option(s) for s in current_ssee_list]
                dd_ssee.value = new_ssee
                
                txt_new_ssee.value = ""
            else:
                # Already exists, just select it
                dd_ssee.value = new_ssee
            
            dlg_add_ssee.open = False
            page.update()

    dlg_add_ssee = ft.AlertDialog(
        modal=True,
        title=ft.Text("Agregar Nuevo SSEE"),
        content=txt_new_ssee,
        actions=[
            ft.TextButton(content=ft.Text("Cancelar"), on_click=close_add_ssee),
            ft.TextButton(content=ft.Text("Guardar"), on_click=save_new_ssee),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    page.overlay.append(dlg_add_ssee)

    def open_add_ssee_dialog(e):
        dlg_add_ssee.open = True
        page.update()

    btn_add_ssee = ft.IconButton(
        icon=ft.Icons.ADD_CIRCLE_OUTLINE,
        on_click=open_add_ssee_dialog,
        tooltip="Agregar nuevo SSEE"
    )

    # 5. Description
    txt_description = ft.TextField(
        label="Descripción Breve",
        hint_text="Ej: ROTURA DE ESPEJO RETROVISOR",
        expand=True,
        capitalization=ft.TextCapitalization.CHARACTERS
    )

    # Status result
    txt_result = ft.Text()

    def generate_folders(e):
        base_dir = txt_directory.value
        date_str = txt_date.value
        event_type = dd_event_type.value
        ssee = dd_ssee.value
        description = txt_description.value.strip()

        if not all([base_dir, date_str, event_type, ssee, description]):
            # Show error dialog
            def close_error(e):
                err_dlg.open = False
                page.update()

            err_dlg = ft.AlertDialog(
                title=ft.Text("Error"),
                content=ft.Text("Por favor complete todos los campos, incluyendo la descripción."),
                actions=[ft.TextButton(content=ft.Text("OK"), on_click=close_error)],
            )
            page.dialog = err_dlg
            err_dlg.open = True
            page.update()
            return

        # Sanitize description
        safe_description = "".join(x for x in description if x.isalnum() or x in " -_").strip().upper()
        
        folder_name = f"{date_str} {event_type} {ssee} {safe_description}"
        full_path = os.path.join(base_dir, folder_name)

        try:
            # Create main folder
            os.makedirs(full_path, exist_ok=True)

            # Create subfolders
            for sub in DEFAULT_SUBFOLDERS:
                os.makedirs(os.path.join(full_path, sub), exist_ok=True)

            txt_result.value = f"Éxito: Carpeta creada en\n{full_path}"
            txt_result.color = "green"
            
            # Open the folder (Mac specific 'open', Windows 'explorer')
            if os.name == 'nt':
                os.startfile(full_path)
            else:
                import subprocess
                subprocess.call(["open", full_path])

        except Exception as ex:
            txt_result.value = f"Error: {str(ex)}"
            txt_result.color = "red"
        
        page.update()

    btn_generate = ft.ElevatedButton(
        content=ft.Text("Generar Carpeta"),
        icon=ft.Icons.CREATE_NEW_FOLDER,
        on_click=generate_folders,
        style=ft.ButtonStyle(
            color=ft.Colors.WHITE,
            bgcolor=ft.Colors.BLUE,
            padding=20,
        )
    )

    # Layout
    page.add(
        ft.Column(
            [
                ft.Text("Generador de Incidentes", size=30, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Row([txt_directory, btn_directory], alignment=ft.MainAxisAlignment.CENTER),
                ft.Row([txt_date, btn_date, dd_event_type], alignment=ft.MainAxisAlignment.START),
                ft.Row([dd_ssee, btn_add_ssee], alignment=ft.MainAxisAlignment.START),
                txt_description,
                ft.Divider(),
                ft.Container(
                    content=btn_generate,
                    alignment=ft.Alignment(0, 0),
                    padding=10
                ),
                ft.Container(
                    content=txt_result,
                    alignment=ft.Alignment(0, 0),
                    padding=10
                )
            ],
            spacing=20
        )
    )

if __name__ == "__main__":
    ft.app(main, assets_dir="assets")
