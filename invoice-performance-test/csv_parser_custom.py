#!/usr/bin/env python3
"""
CSV-Parser für custom Kunden-Format
Tab-separiert mit 29 Feldern

Beispiel:
13.10.2025	2012220	1	1		1	Rich	Michi	Beispielstr. 1	35555	Hochort	01.01.1970	2	912	1	22.06.2021	DE861231233454543	COBADEFFXXX	Bank Hoch	Michi Rich	1127349	81093274	0	566	RD2	Kleinunternehmer	31.12.9999
"""

import csv
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Customer:
    """Kunden-Datenstruktur"""
    # Basis-Daten
    customer_number: str          # Feld 1: 2012220
    first_name: str               # Feld 7: Michi
    last_name: str                # Feld 6: Rich

    # Adresse
    street: str                   # Feld 8: Beispielstr. 1
    zip_code: str                 # Feld 9: 35555
    city: str                     # Feld 10: Hochort

    # Zusatz-Daten
    birth_date: Optional[str]     # Feld 11: 01.01.1970

    # Bank-Daten
    iban: str                     # Feld 16: DE861231233454543
    bic: str                      # Feld 17: COBADEFFXXX
    bank_name: str                # Feld 18: Bank Hoch
    account_holder: str           # Feld 19: Michi Rich

    # Steuer-Status
    tax_status: str               # Feld 25: Kleinunternehmer / Normal

    # IDs
    contract_number: Optional[str]  # Feld 20: 1127349
    internal_id: Optional[str]      # Feld 21: 81093274

    # Datum
    created_date: Optional[str]     # Feld 0: 13.10.2025
    contract_start: Optional[str]   # Feld 15: 22.06.2021
    contract_end: Optional[str]     # Feld 26: 31.12.9999

    # Weitere Felder (falls benötigt)
    field_24: Optional[str] = None  # RD2
    field_23: Optional[str] = None  # 566

    @property
    def is_kleinunternehmer(self) -> bool:
        """Prüft ob Kunde Kleinunternehmer ist (keine MwSt)"""
        return self.tax_status.lower() == 'kleinunternehmer'

    @property
    def full_name(self) -> str:
        """Vollständiger Name"""
        return f"{self.first_name} {self.last_name}"

    @property
    def display_name(self) -> str:
        """Name für Anzeige"""
        return f"{self.customer_number} - {self.full_name}"


class CustomerCSVParser:
    """Parser für Tab-separierte CSV-Dateien"""

    def __init__(self, csv_file: str, delimiter='\t'):
        self.csv_file = csv_file
        self.delimiter = delimiter

    def parse(self) -> list[Customer]:
        """Liest CSV und gibt Customer-Objekte zurück"""
        customers = []

        with open(self.csv_file, 'r', encoding='utf-8') as f:
            # Keine Header-Zeile, direkt Daten
            reader = csv.reader(f, delimiter=self.delimiter)

            for row_num, row in enumerate(reader, start=1):
                try:
                    customer = self._parse_row(row)
                    customers.append(customer)
                except Exception as e:
                    print(f"FEHLER in Zeile {row_num}: {e}")
                    print(f"  Daten: {row[:5]}...")  # Erste 5 Felder

        print(f"✓ {len(customers):,} Kunden eingelesen aus {self.csv_file}")
        return customers

    def _parse_row(self, row: list) -> Customer:
        """Parsed eine CSV-Zeile zu Customer-Objekt"""

        # Sicherstellen dass genug Felder da sind
        while len(row) < 29:
            row.append('')

        return Customer(
            # Basis
            customer_number=row[1].strip(),
            first_name=row[7].strip(),
            last_name=row[6].strip(),

            # Adresse
            street=row[8].strip(),
            zip_code=row[9].strip(),
            city=row[10].strip(),

            # Geburtsdatum
            birth_date=row[11].strip() if row[11].strip() else None,

            # Bank
            iban=row[16].strip(),
            bic=row[17].strip(),
            bank_name=row[18].strip(),
            account_holder=row[19].strip(),

            # Steuer
            tax_status=row[25].strip() if row[25].strip() else 'Normal',

            # IDs
            contract_number=row[20].strip() if row[20].strip() else None,
            internal_id=row[21].strip() if row[21].strip() else None,

            # Datum
            created_date=row[0].strip() if row[0].strip() else None,
            contract_start=row[15].strip() if row[15].strip() else None,
            contract_end=row[26].strip() if row[26].strip() else None,

            # Weitere
            field_24=row[24].strip() if row[24].strip() else None,
            field_23=row[23].strip() if row[23].strip() else None,
        )

    def export_odoo_format(self, output_file='customers_odoo.csv'):
        """Exportiert in vereinfachtes Odoo-Import-Format"""
        customers = self.parse()

        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            fieldnames = [
                'customer_number', 'name', 'email', 'street', 'zip', 'city',
                'iban', 'bic', 'bank', 'is_kleinunternehmer', 'tax_status'
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=';')
            writer.writeheader()

            for customer in customers:
                writer.writerow({
                    'customer_number': customer.customer_number,
                    'name': customer.full_name,
                    'email': f"{customer.first_name.lower()}.{customer.last_name.lower()}@example.com",
                    'street': customer.street,
                    'zip': customer.zip_code,
                    'city': customer.city,
                    'iban': customer.iban,
                    'bic': customer.bic,
                    'bank': customer.bank_name,
                    'is_kleinunternehmer': '1' if customer.is_kleinunternehmer else '0',
                    'tax_status': customer.tax_status
                })

        print(f"✓ Exportiert nach {output_file} (Odoo-Format)")
        return output_file


def main():
    """Test-Funktion"""
    import sys

    if len(sys.argv) < 2:
        print("Verwendung: python csv_parser_custom.py <input.csv>")
        print("\nBeispiel:")
        print("  python csv_parser_custom.py customers_original.csv")
        sys.exit(1)

    input_file = sys.argv[1]

    print(f"Lese CSV: {input_file}\n")

    parser = CustomerCSVParser(input_file, delimiter='\t')
    customers = parser.parse()

    if customers:
        print(f"\n{'='*60}")
        print("BEISPIEL-KUNDE (erster Datensatz):")
        print(f"{'='*60}")
        c = customers[0]
        print(f"Kundennummer:    {c.customer_number}")
        print(f"Name:            {c.full_name}")
        print(f"Adresse:         {c.street}, {c.zip_code} {c.city}")
        print(f"Bank:            {c.bank_name}")
        print(f"IBAN:            {c.iban}")
        print(f"BIC:             {c.bic}")
        print(f"Steuer-Status:   {c.tax_status}")
        print(f"Kleinunternehmer: {'JA' if c.is_kleinunternehmer else 'NEIN'}")
        print(f"{'='*60}\n")

        # Statistik
        kleinunternehmer_count = sum(1 for c in customers if c.is_kleinunternehmer)
        print("STATISTIK:")
        print(f"  Gesamt:          {len(customers):,} Kunden")
        print(f"  Kleinunternehmer: {kleinunternehmer_count:,} ({kleinunternehmer_count/len(customers)*100:.1f}%)")
        print(f"  Normal:          {len(customers)-kleinunternehmer_count:,} ({(len(customers)-kleinunternehmer_count)/len(customers)*100:.1f}%)")

        # Exportieren
        print("\nExportiere zu Odoo-Format...")
        parser.export_odoo_format()


if __name__ == '__main__':
    main()
