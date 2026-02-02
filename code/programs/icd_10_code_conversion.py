from ICD10CodeLookUp import DiagnosisCodeLookUp

lookup = DiagnosisCodeLookUp()

def icd_to_description(code: str) -> str:
    df = lookup.get_mapping_dataframe(code)
    if df is not None and not df.empty:
        return df.iloc[0]["description"]
    return None


# Keyword search: all codes that mention a given keyword in their description
def description_to_icd(keyword: str) -> list[str]:
    results = lookup.search_by_keyword(keyword)
    if results is not None:
        return results
    else:
        return []
