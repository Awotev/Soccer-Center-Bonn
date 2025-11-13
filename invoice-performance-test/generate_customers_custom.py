#!/usr/bin/env python3
"""
Generiert Test-Kunden im Custom-Format (Tab-separiert, 29 Felder)

Format:
Datum	KdNr	F1	F2	F3	F4	Nachname	Vorname	Straße	PLZ	Ort	Geburtsdatum	F12	F13	F14	Vertragsbeginn	IBAN	BIC	Bank	Kontoinhaber	VertragsNr	InternID	F22	F23	F24	Steuerstatus	Vertragsende	F27	F28
"""

import csv
import random
from datetime import datetime, timedelta


# Beispiel-Daten
FIRST_NAMES = ['Max', 'Anna', 'Tim', 'Lisa', 'Paul', 'Emma', 'Lukas', 'Sophie', 'Felix', 'Laura',
               'Leon', 'Marie', 'Jonas', 'Hannah', 'Noah', 'Lena', 'Ben', 'Mia', 'Elias', 'Emily',
               'Michi', 'Sarah', 'Michael', 'Julia', 'Thomas', 'Katharina', 'Andreas', 'Stefanie']

LAST_NAMES = ['Müller', 'Schmidt', 'Schneider', 'Fischer', 'Weber', 'Meyer', 'Wagner', 'Becker',
              'Schulz', 'Hoffmann', 'Schäfer', 'Koch', 'Bauer', 'Richter', 'Klein', 'Wolf',
              'Schröder', 'Neumann', 'Schwarz', 'Zimmermann', 'Rich', 'Krüger', 'Braun', 'Hofmann']

STREETS = ['Hauptstraße', 'Bahnhofstraße', 'Kirchstraße', 'Dorfstraße', 'Schulstraße',
           'Gartenstraße', 'Marktplatz', 'Poststraße', 'Bergstraße', 'Waldweg',
           'Beispielstr.', 'Musterweg', 'Teststraße', 'Lindenallee', 'Ahornweg']

CITIES = ['Berlin', 'Hamburg', 'München', 'Köln', 'Frankfurt', 'Stuttgart', 'Düsseldorf',
          'Dortmund', 'Essen', 'Leipzig', 'Bremen', 'Dresden', 'Hannover', 'Nürnberg',
          'Bonn', 'Hochort', 'Neudorf', 'Altstadt', 'Bergheim']

BANKS = ['Sparkasse', 'Volksbank', 'Commerzbank', 'Deutsche Bank', 'Postbank',
         'Bank Hoch', 'Stadtsparkasse', 'Raiffeisenbank']

CODES = ['RD1', 'RD2', 'RD3', 'RD4', 'RD5', 'ST1', 'ST2', 'BK1', 'BK2']

# Steuer-Status (30% Kleinunternehmer)
TAX_STATUS = ['Normal', 'Kleinunternehmer']


def generate_iban():
    """Generiert gültig aussehende deutsche IBAN"""
    return f"DE{random.randint(10, 99)}{random.randint(1000000000000000, 9999999999999999)}"


def generate_bic():
    """Generiert gültig aussehende BIC"""
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return f"{''.join(random.choices(letters, k=6))}DEFFXXX"


def generate_date(start_year=2010, end_year=2025):
    """Generiert zufälliges Datum"""
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return (start + timedelta(days=random_days)).strftime('%d.%m.%Y')


def generate_birth_date():
    """Generiert Geburtsdatum (18-80 Jahre alt)"""
    return generate_date(1944, 2007)


def generate_customers(count=10000, output_file='customers_custom.csv'):
    """Generiert Kunden im Custom-Format"""
    print(f"Generiere {count:,} Kunden im Custom-Format...")
    print(f"Format: Tab-separiert, 29 Felder\n")

    start_time = datetime.now()
    start_customer_number = 2000000  # Startnummer

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')

        for i in range(count):
            customer_number = start_customer_number + i + 1
            first_name = random.choice(FIRST_NAMES)
            last_name = random.choice(LAST_NAMES)

            # 30% Kleinunternehmer
            tax_status = random.choices(TAX_STATUS, weights=[70, 30])[0]

            row = [
                # 0: Anlagedatum
                generate_date(2020, 2025),

                # 1: Kundennummer
                str(customer_number),

                # 2-4: IDs (Platzhalter)
                '1',
                '1',
                '',

                # 5: ID
                '1',

                # 6-7: Name
                last_name,
                first_name,

                # 8-10: Adresse
                f"{random.choice(STREETS)} {random.randint(1, 200)}",
                f"{random.randint(10000, 99999)}",
                random.choice(CITIES),

                # 11: Geburtsdatum
                generate_birth_date(),

                # 12-14: IDs
                '2',
                str(random.randint(100, 999)),
                '1',

                # 15: Vertragsbeginn
                generate_date(2018, 2025),

                # 16-19: Bank-Daten
                generate_iban(),
                generate_bic(),
                random.choice(BANKS),
                f"{first_name} {last_name}",

                # 20-21: Vertragsnummer, Interne ID
                str(random.randint(1000000, 9999999)),
                str(random.randint(10000000, 99999999)),

                # 22-23: Werte
                '0',
                str(random.randint(100, 999)),

                # 24: Code
                random.choice(CODES),

                # 25: Steuer-Status
                tax_status,

                # 26: Vertragsende (meist unbefristet)
                '31.12.9999' if random.random() < 0.95 else generate_date(2026, 2030),

                # 27-28: Leer
                '',
                ''
            ]

            writer.writerow(row)

            # Progress
            if (i + 1) % 1000 == 0:
                print(f"  {i+1:,} Kunden generiert...")

    duration = (datetime.now() - start_time).total_seconds()

    # Statistik
    print(f"\n{'='*60}")
    print(f"✓ {count:,} Kunden generiert in {duration:.2f}s")
    print(f"  Datei: {output_file}")

    import os
    file_size = os.path.getsize(output_file)
    print(f"  Größe: {file_size / 1024 / 1024:.2f} MB")

    # Kleinunternehmer-Anteil
    kleinunternehmer_expected = int(count * 0.3)
    print(f"\nStatistik:")
    print(f"  Normal (MwSt):          ~{count - kleinunternehmer_expected:,} ({70}%)")
    print(f"  Kleinunternehmer (0%):  ~{kleinunternehmer_expected:,} ({30}%)")
    print(f"{'='*60}\n")

    return output_file


def create_sample_file():
    """Erstellt kleine Beispiel-Datei mit 10 Kunden"""
    print("Erstelle Beispiel-Datei (10 Kunden)...")
    output = generate_customers(10, 'customers_sample.csv')
    print(f"\n✓ Beispiel erstellt: {output}")
    print("  Öffne mit: cat customers_sample.csv")


if __name__ == '__main__':
    import sys
    import os

    if len(sys.argv) > 1:
        if sys.argv[1] == '--sample':
            create_sample_file()
        elif sys.argv[1] == '--help':
            print("Verwendung: python generate_customers_custom.py [optionen]")
            print("\nOptionen:")
            print("  --sample        Erstellt Beispiel-Datei (10 Kunden)")
            print("  --count N       Anzahl Kunden (default: 10000)")
            print("  --output FILE   Ausgabe-Datei (default: customers_custom.csv)")
            print("\nBeispiele:")
            print("  python generate_customers_custom.py")
            print("  python generate_customers_custom.py --sample")
            print("  python generate_customers_custom.py --count 1000")
        elif sys.argv[1] == '--count':
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
            generate_customers(count)
        else:
            print(f"Unbekannte Option: {sys.argv[1]}")
            print("Verwende --help für Hilfe")
    else:
        # Default: 10.000 Kunden
        output = generate_customers(10000)

        print("Nächste Schritte:")
        print(f"  1. CSV prüfen:  head -n 3 {output}")
        print(f"  2. Parsen:      python csv_parser_custom.py {output}")
        print(f"  3. Odoo-Import: python invoice_generator_odoo_v2.py --customers {output}")
