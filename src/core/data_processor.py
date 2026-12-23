import pandas as pd
from datetime import datetime
from typing import Dict, Any, Optional

class DataProcessor:
    """Clase encargada de la lógica de automatización y procesamiento de datos."""
    
    def __init__(self):
        self.data: Optional[pd.DataFrame] = None

    def load_data_from_dict(self, raw_data: Dict[str, list]) -> pd.DataFrame:
        self.data = pd.DataFrame(raw_data)
        return self.data

    def load_from_csv(self, file_path: str) -> pd.DataFrame:
        self.data = pd.read_csv(file_path)
        return self.data

    def load_from_excel(self, file_path: str) -> pd.DataFrame:
        self.data = pd.read_excel(file_path)
        return self.data

    def filter_data(self, column: str, value: str) -> pd.DataFrame:
        if self.data is None or self.data.empty:
            raise ValueError("No hay datos cargados para filtrar.")
        if column not in self.data.columns:
            raise KeyError(f"La columna '{column}' no existe en los datos.")
        
        filtered_df = self.data[self.data[column].astype(str) == str(value)]
        return filtered_df

    def calculate_age(self, birthdate_column: str = "fecha_nacimiento", new_col: str = "edad_calculada") -> pd.DataFrame:
        """Calcula la edad exacta en años a partir de una columna con fechas de nacimiento (YYYY-MM-DD)."""
        if self.data is None or self.data.empty:
            raise ValueError("No hay datos cargados para procesar.")
        if birthdate_column not in self.data.columns:
            raise KeyError(f"La columna '{birthdate_column}' no existe.")

        # Intentar parsear las fechas forzando formato de fecha real
        birthdates = pd.to_datetime(self.data[birthdate_column], format='mixed', errors='coerce')
        
        # Si la columna eran solo números enteros (como la columna 'edad'), se convierten en NaT
        if birthdates.isna().all():
            raise ValueError(f"La columna '{birthdate_column}' contiene números enteros o texto no reconocido como fecha de nacimiento (ej. YYYY-MM-DD).")

        today = datetime.now()

        # Cálculo dinámico de edad
        self.data[new_col] = birthdates.apply(
            lambda dob: today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day)) if pd.notnull(dob) else None
        )
        return self.data

    def export_to_excel(self, df: pd.DataFrame, output_path: str) -> bool:
        if df.empty:
            raise ValueError("El conjunto de datos a exportar está vacío.")
        if not output_path.endswith('.xlsx'):
            output_path += '.xlsx'
            
        df.to_excel(output_path, index=False)
        return True

    def process_summary(self) -> Dict[str, Any]:
        if self.data is None or self.data.empty:
            raise ValueError("No hay datos cargados para procesar.")
        
        return {
            "total_filas": len(self.data),
            "columnas": list(self.data.columns)
        }