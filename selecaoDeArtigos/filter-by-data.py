import pandas as pd
import sys
import os

class CSVDateFilter:
    def __init__(self, start_year=None, end_year=None, date_column='year'):
        self.start_year = start_year
        self.end_year = end_year
        self.date_column = date_column

    def apply_filter(self, input_csv, output_csv=None):
        df = pd.read_csv(input_csv)
        df.columns = [c.strip().lower() for c in df.columns]

        if self.date_column.lower() not in df.columns:
            raise ValueError(f"Coluna '{self.date_column}' não encontrada no CSV.")

        df[self.date_column] = pd.to_numeric(df[self.date_column].astype(str).str.extract(r'(\d{4})')[0], errors='coerce')

        if self.start_year is not None:
            df = df[df[self.date_column] >= self.start_year]
        if self.end_year is not None:
            df = df[df[self.date_column] <= self.end_year]

        if not output_csv:
            base, ext = os.path.splitext(input_csv)
            output_csv = f"{base}data_filtered{ext}"

        df.to_csv(output_csv, index=False, encoding='utf-8')
        print(f"CSV filtrado por data salvo em: {output_csv}")

        return output_csv


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python csv_date_filter.py arquivo.csv ano_inicial [ano_final] [coluna_data]")
        print("Exemplo: python csv_date_filter.py dados.csv 2022 2025 year")
        sys.exit(1)

    input_csv = sys.argv[1]
    start_year = int(sys.argv[2])
    end_year = int(sys.argv[3]) if len(sys.argv) >= 4 else None
    date_column = sys.argv[4] if len(sys.argv) >= 5 else 'year'

    filterer = CSVDateFilter(start_year=start_year, end_year=end_year, date_column=date_column)
    filterer.apply_filter(input_csv)
