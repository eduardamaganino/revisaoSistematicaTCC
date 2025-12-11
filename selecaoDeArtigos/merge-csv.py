import pandas as pd

def merge_csv(csv1_path, csv2_path, output_csv):
    df1 = pd.read_csv(csv1_path)
    df2 = pd.read_csv(csv2_path)

    df1['source'] = csv1_path
    df2['source'] = csv2_path

    merged_df = pd.concat([df1, df2], ignore_index=True)

    merged_df.to_csv(output_csv, index=False, encoding='utf-8')
    print(f"CSVs combinados com sucesso! Arquivo salvo em: {output_csv}")

if __name__ == "__main__":
    merge_csv(
        "pubmed-originaleeg.filtered_sem_duplicatas_excluded_filtered.csv",
        "exportScopuseeg.filtered_sem_duplicatas_excluded_filtered.csv",
        "csv_combinado.csv"
    )
