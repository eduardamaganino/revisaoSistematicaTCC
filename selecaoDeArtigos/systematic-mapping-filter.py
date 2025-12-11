import csv
import bibtexparser
from bibtexparser.bparser import BibTexParser
from bibtexparser.bwriter import BibTexWriter
from bibtexparser.bibdatabase import BibDatabase
from bibtexparser.customization import add_plaintext_fields
import os
import sys

class BibtexFilter(object):

    def __init__(self):
        self.input_bibtex_file = None
        self.output_bibtex_file = None
        self.output_csv_file = None
        self.search_terms = {}
        self.search_fields = []
        self.start_year = 2022
        self.end_year = 2025
        self.acceptable_publication_types = []

    def has_term(self, entry, field, term):
        try:
            if term.isupper() and term in entry[field]:
                return True
            if term.casefold() in entry[field].casefold():
                return True
        except KeyError:
            pass
        return False

    def add_search_field(self, field):
        self.search_fields.append(field)

    def add_search_terms(self, category, terms):
        self.search_terms[category] = terms

    def set_input_file(self, bibtex_filename):
        self.input_bibtex_file = bibtex_filename

    def set_output_csv_file(self, csv_filename):
        self.output_csv_file = csv_filename

    def set_output_bibtex_file(self, bibtex_filename):
        self.output_bibtex_file = bibtex_filename

    def apply_filters(self):
        # Configura parser
        parser = BibTexParser(
            ignore_nonstandard_types=False,
            homogenize_fields=False,
            common_strings=True,
            customization=add_plaintext_fields
        )

        with open(self.input_bibtex_file, encoding="utf-8") as bibtex_input_file:
            raw_database = parser.parse_file(bibtex_input_file)

        final_database = BibDatabase()

        # Escreve CSV
        with open(self.output_csv_file, 'w', newline='', encoding='utf-8') as csvfile:
            csvwriter = csv.writer(csvfile, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)

            csv_fields = ['id', 'doi', 'title', 'abstract']
            for category in self.search_terms.keys():
                csv_fields.append(category)
            csvwriter.writerow(csv_fields)

            for entry in raw_database.entries:
                if "year" in entry:
                    year = int(entry["year"])
                    if year < self.start_year or year > self.end_year:
                        continue

                if "type" in entry:
                    valid_pubtype = False
                    for pubtype in self.acceptable_publication_types:
                        valid_pubtype |= pubtype in entry["type"].casefold()
                    if not valid_pubtype:
                        continue

                search_results = {}
                for category in self.search_terms.keys():
                    search_results[category] = False
                    for field in self.search_fields:
                        for term in self.search_terms[category]:
                            search_results[category] |= self.has_term(entry, 'plain_' + field, term)

                veredict = all(search_results.values())
                if veredict:
                    final_database.entries.append(entry)

                csv_row = [
                    entry.get('ID', ''),
                    entry.get('doi', ''),
                    entry.get('plain_title', ''),
                    entry.get('plain_abstract', '')
                ]
                for category in search_results.keys():
                    csv_row.append(search_results[category])

                csvwriter.writerow(csv_row)

        writer = BibTexWriter()
        writer.indent = '    '
        with open(self.output_bibtex_file, 'w', encoding='utf-8') as bibtex_output_file:
            bibtex_output_file.write(writer.write(final_database))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python bibtex_filter.py arquivo.bib")
        sys.exit(1)

    bibtex_filename = sys.argv[1]
    basename = os.path.basename(bibtex_filename)
    filename, _ = os.path.splitext(basename)

    bibtex_filter = BibtexFilter()
    bibtex_filter.set_input_file(bibtex_filename)
    bibtex_filter.set_output_csv_file(filename + '.csv.eeg')
    bibtex_filter.set_output_bibtex_file(filename + '.filtered.bib.eeg')

    # Campos para buscar
    bibtex_filter.add_search_field('title')
    bibtex_filter.add_search_field('abstract')
    bibtex_filter.add_search_field('keywords')

    # Categorias (exemplo, podem ser ajustadas)
    bibtex_filter.add_search_terms('population', ['medical application', 'clinical', 'diagnosis', 'healthcare'])
    bibtex_filter.add_search_terms('intervention', ['electroencephalography', 'EEG'])
    bibtex_filter.add_search_terms('control', ['', ''])
    bibtex_filter.add_search_terms('outcome', ['dataset', 'database', 'data set'])

    bibtex_filter.start_year = 2020
    bibtex_filter.end_year = 2025
    bibtex_filter.acceptable_publication_types.append("article")

    bibtex_filter.apply_filters()
