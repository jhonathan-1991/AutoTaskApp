import pytest
import pandas as pd
from src.core.data_processor import DataProcessor

def test_load_data_from_dict():
    processor = DataProcessor()
    sample_data = {"ID": [1, 2], "Nombre": ["Prueba A", "Prueba B"]}
    df = processor.load_data_from_dict(sample_data)
    
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2

def test_filter_data_success():
    processor = DataProcessor()
    sample_data = {
        "Nombre": ["Ana", "Carlos", "Beatriz"],
        "Estado": ["Activo", "Inactivo", "Activo"]
    }
    processor.load_data_from_dict(sample_data)
    
    filtered = processor.filter_data("Estado", "Activo")
    assert len(filtered) == 2
    assert "Carlos" not in filtered["Nombre"].values

def test_filter_data_invalid_column():
    processor = DataProcessor()
    sample_data = {"Col1": [1, 2]}
    processor.load_data_from_dict(sample_data)
    
    with pytest.raises(KeyError, match="La columna 'Inexistente' no existe"):
        processor.filter_data("Inexistente", "1")

def test_process_summary_success():
    processor = DataProcessor()
    sample_data = {"Col1": [10, 20], "Col2": ["A", "B"]}
    processor.load_data_from_dict(sample_data)
    
    summary = processor.process_summary()
    assert summary["total_filas"] == 2

def test_process_summary_empty_raises_error():
    processor = DataProcessor()
    with pytest.raises(ValueError, match="No hay datos cargados para procesar."):
        processor.process_summary()