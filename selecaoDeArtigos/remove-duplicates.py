import pandas as pd

def remove_duplicates(csv_input, csv_output_unique, csv_output_duplicates):
    df = pd.read_csv(csv_input)

    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].astype(str).str.strip().str.lower()

    if 'doi' in df.columns and df['doi'].notna().any():
        chave = 'doi'
    elif 'title' in df.columns:
        chave = 'title'
    else:
        raise ValueError("Nenhuma coluna 'doi' ou 'title' encontrada no CSV.")

    duplicadas = df[df.duplicated(subset=[chave], keep='first')]
    unicas = df.drop_duplicates(subset=[chave], keep='first')

    unicas.to_csv(csv_output_unique, index=False, encoding='utf-8')
    duplicadas.to_csv(csv_output_duplicates, index=False, encoding='utf-8')

    print(f"Total original: {len(df)}")
    print(f"Registros únicos: {len(unicas)} → {csv_output_unique}")
    print(f"Duplicatas: {len(duplicadas)} → {csv_output_duplicates}")

if __name__ == "__main__":
    remove_duplicates(
        "pubmed-originaleeg.filtered_data.csv",
        "pubmed-originaleeg.filtered_sem_duplicatas.csv",
        "pubmed-originaleeg.filtered_duplicadas.csv"
    )