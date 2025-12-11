import csv
import bibtexparser

def bib_to_csv(bib_path, csv_path):
    with open(bib_path, 'r', encoding='utf-8') as bibtex_file:
        bib_database = bibtexparser.load(bibtex_file)

    campos = ['ID', 'year', 'title', 'author', 'journal', 'doi', 'abstract']

    with open(csv_path, 'w', newline='', encoding='utf-8') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=campos)
        writer.writeheader()

        for entry in bib_database.entries:
            linha = {
                'ID': entry.get('ID', entry.get('id', entry.get('plain_ID', entry.get('plain_id', '')))),
                'year': entry.get('year', entry.get('plain_year', '')),
                'title': entry.get('title', entry.get('plain_title', '')),
                'author': entry.get('author', entry.get('plain_author', '')),
                'journal': entry.get('journal', entry.get('plain_journal', '')),
                'doi': entry.get('doi', entry.get('plain_doi', '')),
                'abstract': entry.get('abstract', entry.get('plain_abstract', '')),
            }
            writer.writerow(linha)

    print(f"CSV gerado com sucesso: {csv_path}")

# Exemplo de uso
if __name__ == "__main__":
    bib_to_csv("pubmed-originaleeg.filtered.bib", "pubmed-originaleeg.filtered.csv")
