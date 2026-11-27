import pandas as pd
from fastapi import HTTPException

COLUMN_KEYWORDS = {
    "hse_number":        ["house", "hse", "unit", "house number", "hse number"],
    "tenant_name":       ["tenant", "tenant name", "renter", "occupant"],
    "contact_info":      ["contact", "phone", "mobile", "tel", "contact info"],
    "water_bill":        ["water", "water bill"],
    "electricity_bill":  ["electricity", "electric", "power", "electricity bill"],
    "other_utility_bill":["other", "utility", "misc"],
}

def normalize(text: str) -> str:
    return text.lower().strip()

def find_and_remap(df: pd.DataFrame) -> pd.DataFrame:
    normalized_cols = {normalize(col): col for col in df.columns}
    rename_map = {}
    missing = []
    
    for standard_name, keywords in COLUMN_KEYWORDS.items():
        matched = None

        for actual_normalized, actual_original in normalized_cols.items():
            if any(normalize(kw) in actual_normalized for kw in keywords):
                matched = actual_original
                break

        if matched:
            rename_map[matched] = standard_name
        else:
            missing.append(standard_name)

    if missing:
        raise HTTPException(
            status_code=400,
            detail=f"Could not match required columns: {missing}. Columns found: {list(df.columns)}"
        )

    return df.rename(columns=rename_map)