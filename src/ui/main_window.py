import customtkinter as ct
from tkinter import filedialog
import pandas as pd
from src.core.data_processor import DataProcessor

class App(ct.CTk):
    def __init__(self):
        super().__init__()

        # Configuración principal de la ventana
        self.title("Sistema de Automatización de Tareas")
        self.geometry("850x650")
        ct.set_appearance_mode("Dark")
        ct.set_default_color_theme("blue")

        # Instancia del procesador de datos
        self.processor = DataProcessor()

        # --- Interfaz Gráfica ---
        
        # Título
        self.label_title = ct.CTkLabel(
            self, 
            text="Panel de Automatización de Datos", 
            font=ct.CTkFont(size=22, weight="bold")
        )
        self.label_title.pack(pady=(20, 10))

        # Marco Superior: Carga de Archivos
        self.frame_file = ct.CTkFrame(self)
        self.frame_file.pack(padx=20, pady=10, fill="x")

        self.btn_load_sample = ct.CTkButton(
            self.frame_file, 
            text="Cargar Datos Prueba", 
            command=self.on_load_sample_data
        )
        self.btn_load_sample.pack(side="left", padx=10, pady=10)

        self.btn_select_file = ct.CTkButton(
            self.frame_file, 
            text="Seleccionar Archivo (CSV/Excel)", 
            command=self.on_select_file
        )
        self.btn_select_file.pack(side="left", padx=10, pady=10)

        # Marco Medio: Filtros y Acciones
        self.frame_actions = ct.CTkFrame(self)
        self.frame_actions.pack(padx=20, pady=10, fill="x")

        self.entry_column = ct.CTkEntry(self.frame_actions, placeholder_text="Columna")
        self.entry_column.pack(side="left", padx=10, pady=10)

        self.entry_value = ct.CTkEntry(self.frame_actions, placeholder_text="Valor")
        self.entry_value.pack(side="left", padx=10, pady=10)

        self.btn_filter = ct.CTkButton(
            self.frame_actions, 
            text="Filtrar", 
            command=self.on_filter_data
        )
        self.btn_filter.pack(side="left", padx=10, pady=10)

        self.btn_calculate_age = ct.CTkButton(
            self.frame_actions, 
            text="Calcular Edad", 
            fg_color="#A5382B", 
            hover_color="#8B2E23",
            command=self.on_calculate_age
        )
        self.btn_calculate_age.pack(side="left", padx=10, pady=10)

        self.btn_export = ct.CTkButton(
            self.frame_actions, 
            text="Exportar Excel", 
            fg_color="#27AE60", 
            hover_color="#1E8449",
            command=self.on_export_data
        )
        self.btn_export.pack(side="left", padx=10, pady=10)

        # Marco Inferior: Visualizador de Resultados
        self.textbox_display = ct.CTkTextbox(
            self, 
            wrap="none", 
            font=ct.CTkFont(family="Consolas", size=13)
        )
        self.textbox_display.pack(padx=20, pady=10, fill="both", expand=True)

    # --- Métodos de Interacción / Eventos ---

    def display_dataframe(self, df: pd.DataFrame, title: str = "RESULTADOS"):
        """Muestra un DataFrame en la caja de texto alineado con fuente monoespaciada."""
        self.textbox_display.delete("1.0", "end")
        
        summary = f"=== {title} ===\n"
        summary += f"Registros mostrados: {len(df)} de {len(self.processor.data) if self.processor.data is not None else len(df)}\n"
        summary += "-" * 75 + "\n\n"
        
        # Formatear el DataFrame a string monospaced
        df_string = df.to_string(index=False)
        self.textbox_display.insert("1.0", summary + df_string)

    def on_load_sample_data(self):
        sample_data = {
            "nombre": ["Carlos", "Ana", "Luis", "Marta", "Jorge"],
            "fecha_nacimiento": ["1995-04-12", "1988-11-23", "2001-07-05", "1990-01-30", "1982-09-15"],
            "sexo": ["M", "F", "M", "F", "M"],
            "region": ["Bogota", "Antioquia", "Cundinamarca", "Boyaca", "Caribe"],
            "fumador": ["no", "yes", "no", "no", "yes"],
            "valor_seguro": [12500.50, 18900.00, 3400.20, 7200.80, 24100.00]
        }
        df = self.processor.load_data_from_dict(sample_data)
        self.display_dataframe(df, "DATOS DE PRUEBA CARGADOS (con fechas de nacimiento)")

    def on_select_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Archivos admitidos", "*.csv;*.xlsx"), ("Todos los archivos", "*.*")]
        )
        if not file_path:
            return

        try:
            if file_path.endswith('.csv'):
                df = self.processor.load_from_csv(file_path)
            else:
                df = self.processor.load_from_excel(file_path)
            
            self.display_dataframe(df, f"ARCHIVO CARGADO: {file_path.split('/')[-1]}")
        except Exception as e:
            self.textbox_display.delete("1.0", "end")
            self.textbox_display.insert("1.0", f"Error al cargar archivo: {str(e)}")

    def on_filter_data(self):
        col = self.entry_column.get().strip()
        val = self.entry_value.get().strip()

        if not col or not val:
            self.textbox_display.delete("1.0", "end")
            self.textbox_display.insert("1.0", "Error: Debes ingresar tanto el nombre de la Columna como el Valor a filtrar.")
            return

        try:
            filtered_df = self.processor.filter_data(col, val)
            self.display_dataframe(filtered_df, f"RESULTADOS (Filtrado por '{col}' = '{val}')")
        except Exception as e:
            self.textbox_display.delete("1.0", "end")
            self.textbox_display.insert("1.0", f"Error de filtrado: {str(e)}")

    def on_calculate_age(self):
        col_name = self.entry_column.get().strip()
        if not col_name:
            col_name = "fecha_nacimiento"  # Por defecto busca fecha_nacimiento

        try:
            df = self.processor.calculate_age(birthdate_column=col_name)
            self.display_dataframe(df, f"EDAD CALCULADA DINÁMICAMENTE (Columna usada: '{col_name}')")
        except Exception as e:
            self.textbox_display.delete("1.0", "end")
            self.textbox_display.insert("1.0", f"Error al calcular edad: {str(e)}")

    def on_export_data(self):
        if self.processor.data is None or self.processor.data.empty:
            self.textbox_display.delete("1.0", "end")
            self.textbox_display.insert("1.0", "Error: No hay datos para exportar.")
            return

        output_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel", "*.xlsx")]
        )
        if output_path:
            try:
                self.processor.export_to_excel(self.processor.data, output_path)
                self.textbox_display.insert("end", f"\n\n¡Éxito! Archivo exportado correctamente en: {output_path}")
            except Exception as e:
                self.textbox_display.insert("end", f"\n\nError al exportar: {str(e)}")