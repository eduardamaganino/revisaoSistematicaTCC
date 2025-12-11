import pandas as pd
import sys
import os

class CSVExcludeFilter:
    def __init__(self, exclude_terms=None, title_column='title', abstract_column='abstract'):
        self.exclude_terms = exclude_terms or []
        self.title_column = title_column.lower()
        self.abstract_column = abstract_column.lower()

    def apply_filter(self, input_csv, output_csv=None):
        df = pd.read_csv(input_csv)
        df.columns = [c.strip().lower() for c in df.columns]

        if self.title_column not in df.columns:
            raise ValueError(f"Coluna '{self.title_column}' não encontrada.")
        if self.abstract_column not in df.columns:
            raise ValueError(f"Coluna '{self.abstract_column}' não encontrada.")

        def contains_excluded(text):
            text = str(text)
            for term in self.exclude_terms:
                if term.lower() in text.lower():
                    return True
            return False

        mask = df.apply(lambda row: contains_excluded(row[self.title_column]) or
                                     contains_excluded(row[self.abstract_column]), axis=1)
        filtered_df = df[~mask]

        if not output_csv:
            base, ext = os.path.splitext(input_csv)
            output_csv = f"{base}_excluded_filtered{ext}"

        filtered_df.to_csv(output_csv, index=False, encoding='utf-8')
        print(f"✅ CSV filtrado salvo em: {output_csv}")
        print(f"📄 Total original: {len(df)}, Total após filtro: {len(filtered_df)}")

        return output_csv


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python csv_exclude_filter.py arquivo.csv")
        sys.exit(1)

    input_csv = sys.argv[1]

    exclude_terms = [
        "ecg", "eog", "EOG","ECG",
        "electrocardiogram", "electrocardiography", "electrooculography", "electrooculogram"
        'emotions', 'emotion', 'affective', 'sentiment', 'synthetic', 'sleep', 
        "systematic review", "meta-analysis", "meta analysis", "dataset", "data set", "survey"
    ]

    filterer = CSVExcludeFilter(exclude_terms=exclude_terms)
    filterer.apply_filter(input_csv)
