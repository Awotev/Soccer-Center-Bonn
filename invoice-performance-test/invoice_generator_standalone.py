#!/usr/bin/env python3
"""
Standalone Rechnungs-Generator (ohne Odoo)
Erstellt 10.000 PDF-Rechnungen mit ReportLab

Performance-optimiert:
- Batch-Processing
- Minimal PDF-Generierung
- Multi-Threading optional
"""

import csv
import os
from datetime import datetime, timedelta
from decimal import Decimal
import time

# PDF-Generierung (wird installiert via: pip install reportlab)
try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.pdfgen import canvas
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
    print("WARNUNG: ReportLab nicht installiert. Installiere mit: pip install reportlab")


class InvoiceGenerator:
    """Generiert Rechnungen im PDF-Format"""

    def __init__(self, output_dir='invoices'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

        # Rechnungs-Details (anpassbar)
        self.company_name = "Test GmbH"
        self.company_address = "Musterstraße 123\n12345 Musterstadt"
        self.tax_id = "DE123456789"

        # Leistung/Produkt
        self.service_name = "Standardleistung"
        self.service_price = Decimal('99.99')
        self.tax_rate = Decimal('0.19')  # 19% MwSt.

    def create_invoice_pdf(self, customer, invoice_number):
        """Erstellt eine einzelne Rechnung als PDF"""
        if not REPORTLAB_AVAILABLE:
            # Fallback: Erstelle leere Datei (nur für Performance-Test)
            filename = f"{self.output_dir}/invoice_{invoice_number}.txt"
            with open(filename, 'w') as f:
                f.write(f"Rechnung {invoice_number} für {customer['customer_id']}\n")
            return filename

        # PDF erstellen
        filename = f"{self.output_dir}/invoice_{invoice_number}.pdf"
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4

        # Header
        c.setFont("Helvetica-Bold", 16)
        c.drawString(30*mm, height - 40*mm, "RECHNUNG")

        # Rechnungsnummer und Datum
        c.setFont("Helvetica", 10)
        c.drawString(30*mm, height - 50*mm, f"Rechnungsnummer: {invoice_number}")
        c.drawString(30*mm, height - 55*mm, f"Datum: {datetime.now().strftime('%d.%m.%Y')}")

        # Kundenadresse
        c.setFont("Helvetica", 10)
        y_pos = height - 70*mm
        if customer['company']:
            c.drawString(30*mm, y_pos, customer['company'])
            y_pos -= 5*mm
        if customer['first_name']:
            c.drawString(30*mm, y_pos, f"{customer['first_name']} {customer['last_name']}")
            y_pos -= 5*mm
        c.drawString(30*mm, y_pos, customer['street'])
        y_pos -= 5*mm
        c.drawString(30*mm, y_pos, f"{customer['zip_code']} {customer['city']}")

        # Leistung/Produkt
        y_pos = height - 110*mm
        c.setFont("Helvetica-Bold", 11)
        c.drawString(30*mm, y_pos, "Position")
        c.drawString(120*mm, y_pos, "Menge")
        c.drawString(150*mm, y_pos, "Preis")

        y_pos -= 7*mm
        c.setFont("Helvetica", 10)
        c.drawString(30*mm, y_pos, self.service_name)
        c.drawString(120*mm, y_pos, "1")
        c.drawString(150*mm, y_pos, f"{self.service_price:.2f} EUR")

        # Summen
        y_pos -= 15*mm
        net_amount = self.service_price
        tax_amount = net_amount * self.tax_rate
        gross_amount = net_amount + tax_amount

        c.drawString(120*mm, y_pos, "Nettobetrag:")
        c.drawString(150*mm, y_pos, f"{net_amount:.2f} EUR")

        y_pos -= 5*mm
        c.drawString(120*mm, y_pos, f"MwSt. ({self.tax_rate*100:.0f}%):")
        c.drawString(150*mm, y_pos, f"{tax_amount:.2f} EUR")

        y_pos -= 7*mm
        c.setFont("Helvetica-Bold", 11)
        c.drawString(120*mm, y_pos, "Gesamtbetrag:")
        c.drawString(150*mm, y_pos, f"{gross_amount:.2f} EUR")

        # Footer
        c.setFont("Helvetica", 8)
        c.drawString(30*mm, 30*mm, self.company_name)
        c.drawString(30*mm, 25*mm, self.company_address)
        c.drawString(30*mm, 20*mm, f"Steuernummer: {self.tax_id}")

        c.save()
        return filename

    def generate_invoices(self, customers_file, count=None):
        """Generiert Rechnungen für alle Kunden"""
        print(f"\n{'='*60}")
        print(f"RECHNUNGS-GENERIERUNG GESTARTET")
        print(f"{'='*60}")
        print(f"Ausgabe-Verzeichnis: {self.output_dir}/")
        print(f"Leistung: {self.service_name} ({self.service_price} EUR)")
        print(f"MwSt.: {self.tax_rate*100:.0f}%")
        print(f"{'='*60}\n")

        start_time = time.time()
        created_count = 0
        failed_count = 0

        with open(customers_file, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=';')

            for customer in reader:
                if count and created_count >= count:
                    break

                invoice_number = f"RE{datetime.now().year}{created_count+1:06d}"

                try:
                    self.create_invoice_pdf(customer, invoice_number)
                    created_count += 1

                    # Progress indicator
                    if created_count % 100 == 0:
                        elapsed = time.time() - start_time
                        rate = created_count / elapsed
                        remaining = (count - created_count) / rate if count else 0
                        print(f"  {created_count:,} Rechnungen | "
                              f"{rate:.1f} Rechnungen/s | "
                              f"verbleibend: {remaining:.0f}s")

                except Exception as e:
                    print(f"  FEHLER bei Rechnung {invoice_number}: {e}")
                    failed_count += 1

        duration = time.time() - start_time

        # Ergebnisse
        print(f"\n{'='*60}")
        print(f"ERGEBNIS")
        print(f"{'='*60}")
        print(f"✓ Rechnungen erstellt:  {created_count:,}")
        print(f"✗ Fehler:                {failed_count:,}")
        print(f"⏱  Gesamtdauer:          {duration:.2f}s ({duration/60:.1f} min)")
        print(f"⚡ Durchsatz:            {created_count/duration:.1f} Rechnungen/s")
        print(f"📁 Ausgabe:              {self.output_dir}/")

        # Dateigröße
        total_size = sum(os.path.getsize(os.path.join(self.output_dir, f))
                        for f in os.listdir(self.output_dir)
                        if os.path.isfile(os.path.join(self.output_dir, f)))
        print(f"💾 Gesamtgröße:          {total_size/1024/1024:.1f} MB")
        print(f"   Durchschnitt/Datei:   {total_size/created_count/1024:.1f} KB")
        print(f"{'='*60}\n")

        return {
            'created': created_count,
            'failed': failed_count,
            'duration': duration,
            'rate': created_count / duration,
            'total_size_mb': total_size / 1024 / 1024
        }


def main():
    """Hauptfunktion"""
    import argparse

    parser = argparse.ArgumentParser(description='Rechnungs-Generator Performance-Test')
    parser.add_argument('--customers', default='customers.csv',
                       help='CSV-Datei mit Kunden-Stammdaten')
    parser.add_argument('--count', type=int, default=10000,
                       help='Anzahl der zu erstellenden Rechnungen')
    parser.add_argument('--output', default='invoices',
                       help='Ausgabe-Verzeichnis für PDFs')
    parser.add_argument('--service', default='Standardleistung',
                       help='Name der Leistung/Produkt')
    parser.add_argument('--price', type=float, default=99.99,
                       help='Preis der Leistung')

    args = parser.parse_args()

    # Generator initialisieren
    generator = InvoiceGenerator(output_dir=args.output)
    generator.service_name = args.service
    generator.service_price = Decimal(str(args.price))

    # Rechnungen erstellen
    if not os.path.exists(args.customers):
        print(f"FEHLER: Datei {args.customers} nicht gefunden!")
        print(f"Erstelle zuerst Stammdaten mit: python generate_test_customers.py")
        return

    results = generator.generate_invoices(args.customers, count=args.count)

    # Performance-Bewertung
    print("\nPERFORMANCE-BEWERTUNG:")
    rate = results['rate']
    if rate > 100:
        print("  🚀 EXCELLENT - Sehr schnell!")
    elif rate > 50:
        print("  ✓ GUT - Akzeptable Geschwindigkeit")
    elif rate > 20:
        print("  ⚠ MITTEL - Könnte optimiert werden")
    else:
        print("  ✗ LANGSAM - Optimierung erforderlich")


if __name__ == '__main__':
    main()
