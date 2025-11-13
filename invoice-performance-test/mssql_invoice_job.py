#!/usr/bin/env python3
"""
MS SQL Server Integration für nächtliche Rechnungs-Erstellung

Workflow:
1. Stammdaten aus MS-Datenbank laden
2. Neue Rechnungen identifizieren
3. Rechnungen erstellen (PDF oder Odoo)
4. Status in Datenbank aktualisieren
5. Log-Datei schreiben

Setup:
- pip install pyodbc (Windows)
- pip install pymssql (Linux/Mac)
"""

import csv
import os
import time
from datetime import datetime
import logging

# MS SQL Server Treiber (wähle einen)
try:
    import pyodbc
    DRIVER = 'pyodbc'
except ImportError:
    try:
        import pymssql
        DRIVER = 'pymssql'
    except ImportError:
        print("FEHLER: Kein MS SQL Treiber installiert!")
        print("Installiere: pip install pyodbc (Windows) oder pip install pymssql (Linux/Mac)")
        exit(1)


class MSSQLInvoiceJob:
    """Batch-Job für automatische Rechnungserstellung aus MS SQL"""

    def __init__(self, server, database, username, password, log_dir='logs'):
        """Verbindung zu MS SQL Server herstellen"""
        self.server = server
        self.database = database
        self.username = username
        self.log_dir = log_dir

        os.makedirs(log_dir, exist_ok=True)

        # Logging einrichten
        log_file = f"{log_dir}/invoice_job_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

        # Verbindung herstellen
        self.logger.info(f"Verbinde zu MS SQL Server: {server} (DB: {database})...")

        if DRIVER == 'pyodbc':
            connection_string = (
                f'DRIVER={{ODBC Driver 17 for SQL Server}};'
                f'SERVER={server};'
                f'DATABASE={database};'
                f'UID={username};'
                f'PWD={password}'
            )
            self.conn = pyodbc.connect(connection_string)
        else:  # pymssql
            self.conn = pymssql.connect(
                server=server,
                database=database,
                user=username,
                password=password
            )

        self.cursor = self.conn.cursor()
        self.logger.info("✓ Verbindung hergestellt")

    def update_customer_master_data(self):
        """Stammdaten aus MS SQL laden und aktualisieren"""
        self.logger.info("\n=== SCHRITT 1: Stammdaten aktualisieren ===")

        query = """
        SELECT
            customer_id,
            first_name,
            last_name,
            company_name,
            email,
            street,
            zip_code,
            city,
            country,
            tax_id,
            last_updated
        FROM customers
        WHERE active = 1
        """

        self.cursor.execute(query)
        rows = self.cursor.fetchall()

        # In CSV exportieren (für weitere Verarbeitung)
        output_file = 'customers_from_mssql.csv'
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile, delimiter=';')
            writer.writerow([
                'customer_id', 'first_name', 'last_name', 'company',
                'email', 'street', 'zip_code', 'city', 'country', 'tax_id'
            ])

            for row in rows:
                writer.writerow(row[:-1])  # ohne last_updated

        self.logger.info(f"✓ {len(rows):,} Kunden-Stammdaten exportiert nach {output_file}")
        return output_file, len(rows)

    def get_pending_invoices(self):
        """Identifiziert Kunden, für die Rechnungen erstellt werden sollen"""
        self.logger.info("\n=== SCHRITT 2: Neue Rechnungen identifizieren ===")

        # Beispiel-Query: Alle Kunden mit offenen Leistungen
        query = """
        SELECT
            pi.invoice_request_id,
            pi.customer_id,
            c.email,
            pi.service_name,
            pi.service_amount,
            pi.invoice_date,
            pi.description
        FROM pending_invoices pi
        JOIN customers c ON pi.customer_id = c.customer_id
        WHERE pi.invoice_created = 0
          AND pi.invoice_date <= GETDATE()
          AND c.active = 1
        ORDER BY pi.invoice_date
        """

        self.cursor.execute(query)
        pending = self.cursor.fetchall()

        self.logger.info(f"✓ {len(pending):,} offene Rechnungsanforderungen gefunden")
        return pending

    def create_invoices(self, pending_invoices):
        """Erstellt Rechnungen für alle offenen Anforderungen"""
        self.logger.info("\n=== SCHRITT 3: Rechnungen erstellen ===")

        created_count = 0
        failed_count = 0
        start_time = time.time()

        for invoice_request in pending_invoices:
            request_id, customer_id, email, service_name, amount, invoice_date, description = invoice_request

            try:
                # Hier würdest du den eigentlichen Rechnungs-Generator aufrufen
                # Beispiel:
                # invoice_file = self.generate_pdf_invoice(customer_id, service_name, amount)
                # oder:
                # invoice_id = self.create_odoo_invoice(customer_id, service_name, amount)

                # DEMO: Simuliere Rechnungserstellung
                invoice_number = f"RE{datetime.now().year}{created_count+1:06d}"
                invoice_file = f"invoices/{invoice_number}.pdf"

                # Hier würdest du die echte PDF-Generierung aufrufen
                # Für jetzt: Simuliere mit Wartezeit
                # time.sleep(0.01)  # 10ms pro Rechnung = 100 Rechnungen/s

                # Status in Datenbank aktualisieren
                self.mark_invoice_created(request_id, invoice_number, invoice_file)

                created_count += 1

                if created_count % 100 == 0:
                    elapsed = time.time() - start_time
                    rate = created_count / elapsed
                    self.logger.info(f"  {created_count:,} Rechnungen | {rate:.1f} Rechnungen/s")

            except Exception as e:
                self.logger.error(f"FEHLER bei Request {request_id}: {e}")
                failed_count += 1

        duration = time.time() - start_time

        self.logger.info(f"\n✓ {created_count:,} Rechnungen erstellt in {duration:.1f}s")
        self.logger.info(f"✗ {failed_count:,} Fehler")

        return created_count, failed_count

    def mark_invoice_created(self, request_id, invoice_number, invoice_file):
        """Markiert Rechnung als erstellt in der Datenbank"""
        query = """
        UPDATE pending_invoices
        SET invoice_created = 1,
            invoice_number = ?,
            invoice_file = ?,
            created_date = GETDATE()
        WHERE invoice_request_id = ?
        """

        self.cursor.execute(query, (invoice_number, invoice_file, request_id))
        self.conn.commit()

    def run(self):
        """Führt den kompletten Batch-Job aus"""
        self.logger.info("\n" + "="*60)
        self.logger.info("MS SQL RECHNUNGS-JOB GESTARTET")
        self.logger.info("="*60)
        self.logger.info(f"Server: {self.server}")
        self.logger.info(f"Datenbank: {self.database}")
        self.logger.info(f"Start: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        self.logger.info("="*60)

        start_time = time.time()

        try:
            # Schritt 1: Stammdaten aktualisieren
            customers_file, customer_count = self.update_customer_master_data()

            # Schritt 2: Neue Rechnungen identifizieren
            pending = self.get_pending_invoices()

            if not pending:
                self.logger.info("\n✓ Keine offenen Rechnungen gefunden. Job beendet.")
                return

            # Schritt 3: Rechnungen erstellen
            created, failed = self.create_invoices(pending)

            # Ergebnis
            duration = time.time() - start_time
            self.logger.info("\n" + "="*60)
            self.logger.info("JOB ABGESCHLOSSEN")
            self.logger.info("="*60)
            self.logger.info(f"Kunden (Stammdaten):     {customer_count:,}")
            self.logger.info(f"Rechnungen (identifiziert): {len(pending):,}")
            self.logger.info(f"Rechnungen (erstellt):   {created:,}")
            self.logger.info(f"Fehler:                  {failed:,}")
            self.logger.info(f"Gesamtdauer:             {duration:.1f}s ({duration/60:.1f} min)")
            self.logger.info("="*60)

        except Exception as e:
            self.logger.error(f"KRITISCHER FEHLER: {e}", exc_info=True)
            raise

        finally:
            self.close()

    def close(self):
        """Schließt die Datenbankverbindung"""
        if hasattr(self, 'cursor'):
            self.cursor.close()
        if hasattr(self, 'conn'):
            self.conn.close()
        self.logger.info("✓ Datenbankverbindung geschlossen")


def main():
    """Hauptfunktion für Cron-Job"""
    import argparse

    parser = argparse.ArgumentParser(description='MS SQL Rechnungs-Batch-Job')
    parser.add_argument('--server', required=True,
                       help='MS SQL Server (z.B. server.database.windows.net)')
    parser.add_argument('--database', required=True,
                       help='Datenbank-Name')
    parser.add_argument('--user', required=True,
                       help='Username')
    parser.add_argument('--password', required=True,
                       help='Password')
    parser.add_argument('--log-dir', default='logs',
                       help='Verzeichnis für Log-Dateien')

    args = parser.parse_args()

    # Job ausführen
    job = MSSQLInvoiceJob(
        server=args.server,
        database=args.database,
        username=args.user,
        password=args.password,
        log_dir=args.log_dir
    )

    job.run()


# Beispiel-SQL-Schema für MS SQL Server
SQL_SCHEMA = """
-- Kunden-Tabelle (Stammdaten)
CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    first_name NVARCHAR(100),
    last_name NVARCHAR(100),
    company_name NVARCHAR(200),
    email NVARCHAR(255),
    street NVARCHAR(200),
    zip_code VARCHAR(10),
    city NVARCHAR(100),
    country NVARCHAR(100),
    tax_id VARCHAR(50),
    active BIT DEFAULT 1,
    last_updated DATETIME DEFAULT GETDATE()
);

-- Rechnungsanforderungen
CREATE TABLE pending_invoices (
    invoice_request_id INT PRIMARY KEY IDENTITY(1,1),
    customer_id VARCHAR(20) REFERENCES customers(customer_id),
    service_name NVARCHAR(200),
    service_amount DECIMAL(10,2),
    invoice_date DATE,
    description NVARCHAR(500),
    invoice_created BIT DEFAULT 0,
    invoice_number VARCHAR(50),
    invoice_file NVARCHAR(500),
    created_date DATETIME,
    created_at DATETIME DEFAULT GETDATE()
);

-- Beispiel-Daten einfügen
INSERT INTO customers (customer_id, first_name, last_name, email, street, zip_code, city, country)
VALUES ('KD000001', 'Max', 'Mustermann', 'max@example.com', 'Musterstr. 1', '12345', 'Berlin', 'Deutschland');

INSERT INTO pending_invoices (customer_id, service_name, service_amount, invoice_date, description)
VALUES ('KD000001', 'Monatliche Gebühr', 99.99, '2025-11-13', 'Monatsbeitrag November 2025');
"""


if __name__ == '__main__':
    main()
