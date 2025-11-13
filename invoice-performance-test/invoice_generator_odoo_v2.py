#!/usr/bin/env python3
"""
Odoo Rechnungs-Generator V2
- Support für Custom-CSV-Format (Tab-separiert)
- Kleinunternehmer-Logik (keine MwSt)
- Produkt vs. Leistung
- Variable Preise
- Performance-Optimierungen
"""

import time
from datetime import datetime
import xmlrpc.client
from csv_parser_custom import CustomerCSVParser, Customer


class OdooInvoiceGeneratorV2:
    """Erweiterte Version mit Kleinunternehmer-Support"""

    def __init__(self, url, db, username, password):
        """Verbindung zu Odoo herstellen"""
        self.url = url
        self.db = db
        self.username = username
        self.password = password

        print(f"Verbinde zu Odoo: {url} (DB: {db})...")

        # Authentifizierung
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        self.uid = common.authenticate(db, username, password, {})

        if not self.uid:
            raise Exception("Authentifizierung fehlgeschlagen!")

        print(f"✓ Verbunden als User-ID: {self.uid}")

        # Models-API
        self.models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        # Cache für Partner-IDs
        self._partner_cache = {}
        self._product_cache = {}
        self._tax_cache = {}

    def _get_or_create_tax(self, tax_rate=19.0, name=None):
        """Holt oder erstellt Steuer-Satz"""
        if tax_rate == 0:
            # Suche nach 0% Steuer (Kleinunternehmer)
            cache_key = 'tax_0'
            if cache_key in self._tax_cache:
                return self._tax_cache[cache_key]

            tax_ids = self.models.execute_kw(
                self.db, self.uid, self.password, 'account.tax', 'search',
                [[['amount', '=', 0], ['type_tax_use', '=', 'sale']]]
            )

            if not tax_ids:
                # Erstelle 0% Steuer für Kleinunternehmer
                tax_data = {
                    'name': 'Kleinunternehmer (§19 UStG)',
                    'amount': 0,
                    'type_tax_use': 'sale',
                    'description': '0% (Kleinunternehmer)',
                }
                tax_id = self.models.execute_kw(
                    self.db, self.uid, self.password, 'account.tax', 'create',
                    [tax_data]
                )
                print(f"  ✓ Steuer erstellt: Kleinunternehmer (0%)")
            else:
                tax_id = tax_ids[0]

            self._tax_cache[cache_key] = tax_id
            return tax_id

        else:
            # Standard-Steuer (19% oder 7%)
            cache_key = f'tax_{int(tax_rate)}'
            if cache_key in self._tax_cache:
                return self._tax_cache[cache_key]

            tax_ids = self.models.execute_kw(
                self.db, self.uid, self.password, 'account.tax', 'search',
                [[['amount', '=', tax_rate], ['type_tax_use', '=', 'sale']]]
            )

            if tax_ids:
                self._tax_cache[cache_key] = tax_ids[0]
                return tax_ids[0]

            # Erstelle Steuer
            tax_data = {
                'name': name or f'MwSt {int(tax_rate)}%',
                'amount': tax_rate,
                'type_tax_use': 'sale',
                'description': f'{int(tax_rate)}%',
            }
            tax_id = self.models.execute_kw(
                self.db, self.uid, self.password, 'account.tax', 'create',
                [tax_data]
            )
            print(f"  ✓ Steuer erstellt: {int(tax_rate)}%")
            self._tax_cache[cache_key] = tax_id
            return tax_id

    def create_or_get_partner(self, customer: Customer):
        """Erstellt oder holt Odoo-Partner (Kunde)"""
        # Cache prüfen
        if customer.customer_number in self._partner_cache:
            return self._partner_cache[customer.customer_number]

        # Suche nach existierendem Partner (nach Kundennummer)
        partner_ids = self.models.execute_kw(
            self.db, self.uid, self.password, 'res.partner', 'search',
            [[['ref', '=', customer.customer_number]]]
        )

        if partner_ids:
            self._partner_cache[customer.customer_number] = partner_ids[0]
            return partner_ids[0]

        # Partner erstellen
        partner_data = {
            'name': customer.full_name,
            'ref': customer.customer_number,  # Kundennummer als Referenz
            'email': f"{customer.first_name.lower()}.{customer.last_name.lower()}@example.com",
            'street': customer.street,
            'zip': customer.zip_code,
            'city': customer.city,
            'country_id': self._get_country_id('Deutschland'),
            'is_company': False,
            'customer_rank': 1,  # Ist Kunde
        }

        # Kleinunternehmer-Property (wenn Odoo es unterstützt)
        if customer.is_kleinunternehmer:
            partner_data['comment'] = 'Kleinunternehmer gem. §19 UStG'

        partner_id = self.models.execute_kw(
            self.db, self.uid, self.password, 'res.partner', 'create',
            [partner_data]
        )

        self._partner_cache[customer.customer_number] = partner_id
        return partner_id

    def _get_country_id(self, country_name='Deutschland'):
        """Ermittelt Country-ID"""
        country_ids = self.models.execute_kw(
            self.db, self.uid, self.password, 'res.country', 'search',
            [[['name', '=', country_name]]]
        )
        return country_ids[0] if country_ids else False

    def get_or_create_product(self, product_name, product_type='service', price=99.99):
        """Holt oder erstellt Produkt/Leistung"""
        cache_key = f"{product_type}_{product_name}"
        if cache_key in self._product_cache:
            return self._product_cache[cache_key]

        # Suche nach existierendem Produkt
        product_ids = self.models.execute_kw(
            self.db, self.uid, self.password, 'product.product', 'search',
            [[['name', '=', product_name], ['type', '=', product_type]]]
        )

        if product_ids:
            self._product_cache[cache_key] = product_ids[0]
            return product_ids[0]

        # Produkt erstellen
        product_data = {
            'name': product_name,
            'type': product_type,  # 'service' oder 'product'
            'list_price': price,
            'invoice_policy': 'order',
            'sale_ok': True,
        }

        product_id = self.models.execute_kw(
            self.db, self.uid, self.password, 'product.product', 'create',
            [product_data]
        )

        print(f"  ✓ {product_type.title()} erstellt: {product_name} ({price}€)")
        self._product_cache[cache_key] = product_id
        return product_id

    def create_invoice(self, customer: Customer, product_id, quantity=1, price=99.99):
        """Erstellt Rechnung in Odoo"""

        # Steuer-Satz basierend auf Kleinunternehmer-Status
        if customer.is_kleinunternehmer:
            tax_id = self._get_or_create_tax(0)
            tax_ids = [[6, 0, [tax_id]]]  # Odoo Many2many Format
        else:
            tax_id = self._get_or_create_tax(19)
            tax_ids = [[6, 0, [tax_id]]]

        # Partner erstellen/holen
        partner_id = self.create_or_get_partner(customer)

        # Rechnungskopf
        invoice_data = {
            'partner_id': partner_id,
            'move_type': 'out_invoice',
            'invoice_date': datetime.now().strftime('%Y-%m-%d'),
            'ref': customer.customer_number,  # Kundennummer als Referenz
            'invoice_line_ids': [(0, 0, {
                'product_id': product_id,
                'quantity': quantity,
                'price_unit': price,
                'tax_ids': tax_ids,
            })],
        }

        # Kleinunternehmer-Hinweis im Rechnungstext
        if customer.is_kleinunternehmer:
            invoice_data['narration'] = (
                'Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.'
            )

        invoice_id = self.models.execute_kw(
            self.db, self.uid, self.password, 'account.move', 'create',
            [invoice_data]
        )

        # Rechnung bestätigen (Draft → Posted)
        try:
            self.models.execute_kw(
                self.db, self.uid, self.password, 'account.move', 'action_post',
                [[invoice_id]]
            )
        except Exception as e:
            print(f"  ⚠ Warnung: Rechnung konnte nicht gebucht werden: {e}")
            # Trotzdem weitermachen (Rechnung bleibt im Draft)

        return invoice_id

    def generate_invoices(self, customers_file, count=None,
                         item_name='Standardleistung',
                         item_type='service',
                         price=99.99):
        """Generiert Rechnungen für Kunden aus CSV"""

        print(f"\n{'='*60}")
        print(f"ODOO RECHNUNGS-GENERIERUNG V2")
        print(f"{'='*60}")
        print(f"Odoo URL: {self.url}")
        print(f"Datenbank: {self.db}")
        print(f"Item: {item_name}")
        print(f"Typ: {item_type}")
        print(f"Preis: {price}€")
        print(f"{'='*60}\n")

        start_time = time.time()
        created_count = 0
        failed_count = 0
        kleinunternehmer_count = 0
        normal_count = 0

        # CSV parsen
        print("Parse CSV-Datei...")
        parser = CustomerCSVParser(customers_file, delimiter='\t')
        customers = parser.parse()

        if count:
            customers = customers[:count]

        print(f"  ✓ {len(customers):,} Kunden geladen\n")

        # Produkt/Leistung erstellen
        print("Erstelle/Suche Produkt...")
        product_id = self.get_or_create_product(item_name, item_type, price)
        print(f"  ✓ Produkt-ID: {product_id}\n")

        # Steuern vorbereiten
        print("Prüfe Steuern...")
        self._get_or_create_tax(19)  # Normal
        self._get_or_create_tax(0)   # Kleinunternehmer
        print("  ✓ Steuern bereit\n")

        print("Erstelle Rechnungen...")
        print(f"{'='*60}\n")

        for idx, customer in enumerate(customers):
            try:
                invoice_id = self.create_invoice(customer, product_id, price=price)
                created_count += 1

                # Statistik
                if customer.is_kleinunternehmer:
                    kleinunternehmer_count += 1
                else:
                    normal_count += 1

                # Progress
                if created_count % 10 == 0:
                    elapsed = time.time() - start_time
                    rate = created_count / elapsed if elapsed > 0 else 0
                    remaining_count = len(customers) - created_count
                    remaining_time = remaining_count / rate if rate > 0 else 0

                    print(f"  {created_count:,}/{len(customers):,} | "
                          f"{rate:.2f} Rechnungen/s | "
                          f"verbleibend: ~{remaining_time:.0f}s")

            except Exception as e:
                print(f"  ✗ FEHLER bei Kunde {customer.customer_number}: {e}")
                failed_count += 1

        duration = time.time() - start_time

        # Ergebnisse
        print(f"\n{'='*60}")
        print(f"ERGEBNIS")
        print(f"{'='*60}")
        print(f"✓ Rechnungen erstellt:      {created_count:,}")
        print(f"  - Normal (19% MwSt):      {normal_count:,}")
        print(f"  - Kleinunternehmer (0%):  {kleinunternehmer_count:,}")
        print(f"✗ Fehler:                    {failed_count:,}")
        print(f"⏱  Gesamtdauer:              {duration:.2f}s ({duration/60:.1f} min)")
        print(f"⚡ Durchsatz:                {created_count/duration:.2f} Rechnungen/s")
        print(f"{'='*60}\n")

        return {
            'created': created_count,
            'normal': normal_count,
            'kleinunternehmer': kleinunternehmer_count,
            'failed': failed_count,
            'duration': duration,
            'rate': created_count / duration if duration > 0 else 0
        }


def main():
    """Hauptfunktion"""
    import argparse
    import os

    parser = argparse.ArgumentParser(
        description='Odoo Rechnungs-Generator V2 (mit Kleinunternehmer-Support)'
    )
    parser.add_argument('--url', required=True,
                       help='Odoo URL (z.B. http://localhost:8069)')
    parser.add_argument('--db', required=True,
                       help='Datenbank-Name')
    parser.add_argument('--user', required=True,
                       help='Odoo Username')
    parser.add_argument('--password', required=True,
                       help='Odoo Password')
    parser.add_argument('--customers', default='customers_custom.csv',
                       help='CSV-Datei (Tab-separiert)')
    parser.add_argument('--count', type=int,
                       help='Anzahl Rechnungen (default: alle)')
    parser.add_argument('--item', default='Monatliche Gebühr',
                       help='Produkt/Leistungsname')
    parser.add_argument('--type', choices=['service', 'product'],
                       default='service',
                       help='service (Leistung) oder product (Produkt)')
    parser.add_argument('--price', type=float, default=99.99,
                       help='Preis in EUR')

    args = parser.parse_args()

    # Datei-Check
    if not os.path.exists(args.customers):
        print(f"FEHLER: Datei {args.customers} nicht gefunden!")
        print(f"\nErstelle zuerst Test-Daten:")
        print(f"  python generate_customers_custom.py")
        return

    # Warnung
    count_display = f"{args.count:,}" if args.count else "ALLE"
    print(f"\n⚠️  WARNUNG: Du erstellst {count_display} echte Rechnungen in Odoo!")
    print(f"   Odoo: {args.url} (DB: {args.db})")
    print(f"   Item: {args.item} ({args.type})")
    print(f"   Preis: {args.price}€")

    if not args.count or args.count > 100:
        confirm = input("\n   Fortfahren? (ja/nein): ")
        if confirm.lower() != 'ja':
            print("Abgebrochen.")
            return

    # Generator starten
    try:
        generator = OdooInvoiceGeneratorV2(
            url=args.url,
            db=args.db,
            username=args.user,
            password=args.password
        )

        results = generator.generate_invoices(
            customers_file=args.customers,
            count=args.count,
            item_name=args.item,
            item_type=args.type,
            price=args.price
        )

        # Performance-Bewertung
        print("PERFORMANCE-BEWERTUNG:")
        rate = results['rate']
        if rate > 10:
            print("  🚀 EXCELLENT - Sehr schnell für Odoo!")
        elif rate > 5:
            print("  ✓ GUT - Akzeptable Geschwindigkeit")
        elif rate > 2:
            print("  ⚠ MITTEL - Typisch für Odoo XML-RPC")
        else:
            print("  ✗ LANGSAM - Prüfe Netzwerk/Server-Performance")

        # Hochrechnung
        if args.count and args.count < 10000:
            estimated_time = 10000 / rate / 60
            print(f"\nHochrechnung für 10.000 Rechnungen: ~{estimated_time:.1f} Minuten")

    except Exception as e:
        print(f"\n✗ FEHLER: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
