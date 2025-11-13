#!/usr/bin/env python3
"""
Odoo Rechnungs-Generator via XML-RPC API
Erstellt 10.000 Rechnungen direkt in Odoo

Voraussetzungen:
- Odoo-Installation (lokal oder remote)
- API-Zugriff aktiviert
- Credentials (URL, DB, User, Password)
"""

import csv
import time
from datetime import datetime
import xmlrpc.client


class OdooInvoiceGenerator:
    """Generiert Rechnungen in Odoo via XML-RPC"""

    def __init__(self, url, db, username, password):
        """Verbindung zu Odoo herstellen"""
        self.url = url
        self.db = db
        self.username = username

        print(f"Verbinde zu Odoo: {url} (DB: {db})...")

        # Authentifizierung
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        self.uid = common.authenticate(db, username, password, {})

        if not self.uid:
            raise Exception("Authentifizierung fehlgeschlagen!")

        print(f"✓ Verbunden als User-ID: {self.uid}")

        # Models-API
        self.models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

    def create_or_get_customer(self, customer_data):
        """Erstellt Kunden in Odoo oder gibt existierende ID zurück"""
        # Suche nach existierendem Kunden
        customer_ids = self.models.execute_kw(
            self.db, self.uid, self.password, 'res.partner', 'search',
            [[['email', '=', customer_data['email']]]]
        )

        if customer_ids:
            return customer_ids[0]

        # Kunden erstellen
        name = customer_data['company'] if customer_data['company'] else \
               f"{customer_data['first_name']} {customer_data['last_name']}"

        partner_data = {
            'name': name,
            'email': customer_data['email'],
            'street': customer_data['street'],
            'zip': customer_data['zip_code'],
            'city': customer_data['city'],
            'country_id': self._get_country_id('Deutschland'),
            'is_company': bool(customer_data['company']),
            'vat': customer_data['tax_id'] if customer_data['tax_id'] else False,
        }

        partner_id = self.models.execute_kw(
            self.db, self.uid, self.password, 'res.partner', 'create',
            [partner_data]
        )

        return partner_id

    def _get_country_id(self, country_name):
        """Ermittelt Country-ID für Deutschland"""
        country_ids = self.models.execute_kw(
            self.db, self.uid, self.password, 'res.country', 'search',
            [[['name', '=', country_name]]]
        )
        return country_ids[0] if country_ids else False

    def _get_product_id(self, product_name):
        """Ermittelt oder erstellt Produkt"""
        product_ids = self.models.execute_kw(
            self.db, self.uid, self.password, 'product.product', 'search',
            [[['name', '=', product_name]]]
        )

        if product_ids:
            return product_ids[0]

        # Produkt erstellen
        product_data = {
            'name': product_name,
            'type': 'service',
            'list_price': 99.99,
            'invoice_policy': 'order',
        }

        product_id = self.models.execute_kw(
            self.db, self.uid, self.password, 'product.product', 'create',
            [product_data]
        )

        return product_id

    def create_invoice(self, partner_id, product_id, quantity=1, price=99.99):
        """Erstellt eine Rechnung in Odoo"""
        # Rechnungskopf
        invoice_data = {
            'partner_id': partner_id,
            'move_type': 'out_invoice',  # Kundenrechnung
            'invoice_date': datetime.now().strftime('%Y-%m-%d'),
            'invoice_line_ids': [(0, 0, {
                'product_id': product_id,
                'quantity': quantity,
                'price_unit': price,
            })],
        }

        invoice_id = self.models.execute_kw(
            self.db, self.uid, self.password, 'account.move', 'create',
            [invoice_data]
        )

        # Rechnung bestätigen (Draft → Posted)
        self.models.execute_kw(
            self.db, self.uid, self.password, 'account.move', 'action_post',
            [[invoice_id]]
        )

        return invoice_id

    def generate_invoices(self, customers_file, count=None, service_name='Standardleistung', price=99.99):
        """Generiert Rechnungen für alle Kunden"""
        print(f"\n{'='*60}")
        print(f"ODOO RECHNUNGS-GENERIERUNG GESTARTET")
        print(f"{'='*60}")
        print(f"Odoo URL: {self.url}")
        print(f"Datenbank: {self.db}")
        print(f"Leistung: {service_name} ({price} EUR)")
        print(f"{'='*60}\n")

        start_time = time.time()
        created_count = 0
        failed_count = 0

        # Produkt erstellen/holen
        print("Suche/Erstelle Produkt...")
        product_id = self._get_product_id(service_name)
        print(f"✓ Produkt-ID: {product_id}\n")

        with open(customers_file, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=';')

            for customer in reader:
                if count and created_count >= count:
                    break

                try:
                    # Kunde erstellen/holen
                    partner_id = self.create_or_get_customer(customer)

                    # Rechnung erstellen
                    invoice_id = self.create_invoice(partner_id, product_id, price=price)
                    created_count += 1

                    # Progress indicator
                    if created_count % 10 == 0:
                        elapsed = time.time() - start_time
                        rate = created_count / elapsed
                        remaining = (count - created_count) / rate if count else 0
                        print(f"  {created_count:,} Rechnungen | "
                              f"{rate:.2f} Rechnungen/s | "
                              f"verbleibend: {remaining:.0f}s")

                except Exception as e:
                    print(f"  FEHLER bei Kunde {customer['customer_id']}: {e}")
                    failed_count += 1

        duration = time.time() - start_time

        # Ergebnisse
        print(f"\n{'='*60}")
        print(f"ERGEBNIS")
        print(f"{'='*60}")
        print(f"✓ Rechnungen erstellt:  {created_count:,}")
        print(f"✗ Fehler:                {failed_count:,}")
        print(f"⏱  Gesamtdauer:          {duration:.2f}s ({duration/60:.1f} min)")
        print(f"⚡ Durchsatz:            {created_count/duration:.2f} Rechnungen/s")
        print(f"{'='*60}\n")

        return {
            'created': created_count,
            'failed': failed_count,
            'duration': duration,
            'rate': created_count / duration
        }


def main():
    """Hauptfunktion"""
    import argparse

    parser = argparse.ArgumentParser(description='Odoo Rechnungs-Generator Performance-Test')
    parser.add_argument('--url', required=True,
                       help='Odoo URL (z.B. http://localhost:8069)')
    parser.add_argument('--db', required=True,
                       help='Datenbank-Name')
    parser.add_argument('--user', required=True,
                       help='Odoo Username')
    parser.add_argument('--password', required=True,
                       help='Odoo Password')
    parser.add_argument('--customers', default='customers.csv',
                       help='CSV-Datei mit Kunden-Stammdaten')
    parser.add_argument('--count', type=int, default=10,
                       help='Anzahl der zu erstellenden Rechnungen (WARNUNG: erstellt echte Daten!)')
    parser.add_argument('--service', default='Standardleistung',
                       help='Name der Leistung/Produkt')
    parser.add_argument('--price', type=float, default=99.99,
                       help='Preis der Leistung')

    args = parser.parse_args()

    # Warnung bei großen Mengen
    if args.count > 100:
        print(f"\n⚠️  WARNUNG: Du erstellst {args.count:,} echte Rechnungen in Odoo!")
        print(f"   Dies kann nicht rückgängig gemacht werden!")
        confirm = input("   Fortfahren? (ja/nein): ")
        if confirm.lower() != 'ja':
            print("Abgebrochen.")
            return

    # Generator initialisieren
    generator = OdooInvoiceGenerator(
        url=args.url,
        db=args.db,
        username=args.user,
        password=args.password
    )

    # Rechnungen erstellen
    if not os.path.exists(args.customers):
        print(f"FEHLER: Datei {args.customers} nicht gefunden!")
        print(f"Erstelle zuerst Stammdaten mit: python generate_test_customers.py")
        return

    results = generator.generate_invoices(
        args.customers,
        count=args.count,
        service_name=args.service,
        price=args.price
    )

    # Performance-Bewertung
    print("\nPERFORMANCE-BEWERTUNG (Odoo):")
    rate = results['rate']
    if rate > 10:
        print("  🚀 EXCELLENT - Sehr schnell für Odoo!")
    elif rate > 5:
        print("  ✓ GUT - Akzeptable Geschwindigkeit")
    elif rate > 2:
        print("  ⚠ MITTEL - Typisch für Odoo XML-RPC")
    else:
        print("  ✗ LANGSAM - Prüfe Netzwerk/Server-Performance")

    print(f"\nHINWEIS: Odoo XML-RPC ist langsamer als direkte DB-Operationen.")
    print(f"         Für 10.000 Rechnungen: ~{10000/rate/60:.0f} Minuten")


if __name__ == '__main__':
    import os
    main()
