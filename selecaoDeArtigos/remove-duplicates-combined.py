import pandas as pd

def remove_duplicates_by_title(csv_input, csv_output_unique, csv_output_duplicates):
    df = pd.read_csv(csv_input)

    if 'title' not in df.columns:
        print("❌ O arquivo CSV não contém a coluna 'title'.")
        return

    df['title_norm'] = df['title'].astype(str).str.strip().str.lower()

    duplicates_mask = df.duplicated(subset=['title_norm'], keep='first')

    df_unique = df[~duplicates_mask].drop(columns=['title_norm'])
    df_duplicates = df[duplicates_mask].drop(columns=['title_norm'])

    df_unique.to_csv(csv_output_unique, index=False, encoding='utf-8')
    df_duplicates.to_csv(csv_output_duplicates, index=False, encoding='utf-8')

    print(f"Registros únicos: {len(df_unique)}")
    print(f"Duplicados encontrados: {len(df_duplicates)}")

if __name__ == "__main__":
    remove_duplicates_by_title(
        "csv_combinado.csv",                      # CSV de entrada
        "csv_combinado_sem_duplicatas.csv",       # Saída dos únicos
        "csv_combinado_duplicatas.csv"            # Saída das duplicadas
    )
