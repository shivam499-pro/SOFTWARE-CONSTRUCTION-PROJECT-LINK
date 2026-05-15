import pandas as pd


def validate_csv_columns(df: pd.DataFrame, required_columns: list) -> tuple:
    """Validate that CSV has required columns."""
    missing = [col for col in required_columns if col not in df.columns]
    
    if missing:
        return False, f"Missing required columns: {', '.join(missing)}"
    
    return True, "Valid"


def validate_file_type(filename: str, allowed_extensions: set) -> bool:
    """Validate file extension."""
    if '.' not in filename:
        return False
    
    ext = filename.rsplit('.', 1)[1].lower()
    return ext in allowed_extensions