#!/usr/bin/env python3
"""
Generiert Test-Stammdaten für 10.000 Kunden
Ausgabe: customers.csv
"""

import csv
import random
from datetime import datetime

# Beispiel-Daten für realistische Namen
FIRST_NAMES = ['Max', 'Anna', 'Tim', 'Lisa', 'Paul', 'Emma', 'Lukas', 'Sophie', 'Felix', 'Laura',
               'Leon', 'Marie', 'Jonas', 'Hannah', 'Noah', 'Lena', 'Ben', 'Mia', 'Elias', 'Emily']
LAST_NAMES = ['Müller', 'Schmidt', 'Schneider', 'Fischer', 'Weber', 'Meyer', 'Wagner', 'Becker',
              'Schulz', 'Hoffmann', 'Schäfer', 'Koch', 'Bauer', 'Richter', 'Klein', 'Wolf',
              'Schröder', 'Neumann', 'Schwarz', 'Zimmermann']
STREETS = ['Hauptstraße', 'Bahnhofstraße', 'Kirchstraße', 'Dorfstraße', 'Schulstraße',
           'Gartenstraße', 'Marktplatz', 'Poststraße', 'Bergstraße', 'Waldweg']
CITIES = ['Berlin', 'Hamburg', 'München', 'Köln', 'Frankfurt', 'Stuttgart', 'Düsseldorf',
          'Dortmund', 'Essen', 'Leipzig', 'Bremen', 'Dresden', 'Hannover', 'Nürnberg', 'Bonn']

def generate_customers(count=10000, output_file='customers.csv'):
    """Generiert Kunden-Stammdaten"""
    print(f"Generiere {count:,} Kunden-Datensätze...")
    start_time = datetime.now()

    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['customer_id', 'first_name', 'last_name', 'company', 'email',
                      'street', 'zip_code', 'city', 'country', 'tax_id', 'vat_liable']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=';')

        writer.writeheader()

        for i in range(1, count + 1):
            first_name = random.choice(FIRST_NAMES)
            last_name = random.choice(LAST_NAMES)

            # 70% Privatkunden, 30% Firmenkunden
            is_company = random.random() < 0.3

            customer = {
                'customer_id': f'KD{i:06d}',
                'first_name': first_name if not is_company else '',
                'last_name': last_name if not is_company else '',
                'company': f'{last_name} GmbH' if is_company else '',
                'email': f'{first_name.lower()}.{last_name.lower()}{i}@example.com',
                'street': f'{random.choice(STREETS)} {random.randint(1, 150)}',
                'zip_code': f'{random.randint(10000, 99999)}',
                'city': random.choice(CITIES),
                'country': 'Deutschland',
                'tax_id': f'DE{random.randint(100000000, 999999999)}' if is_company else '',
                'vat_liable': 'yes' if is_company else 'no'
            }

            writer.writerow(customer)

            # Progress indicator
            if i % 1000 == 0:
                print(f"  {i:,} Kunden generiert...")

    duration = (datetime.now() - start_time).total_seconds()
    print(f"✓ {count:,} Kunden generiert in {duration:.2f}s")
    print(f"  Datei: {output_file}")
    print(f"  Größe: {round(os.path.getsize(output_file) / 1024 / 1024, 2)} MB")

if __name__ == '__main__':
    import os
    generate_customers(10000)
