# Rechnungs-Performance-Test 🚀

Performance-Test zur Erstellung von 10.000 PDF-Rechnungen mit verschiedenen Backends.

## 📊 Übersicht

Dieses Tool testet, wie schnell 10.000 Rechnungen erstellt werden können:

- **Standalone**: PDF-Generierung mit ReportLab (lokal, ohne Datenbank)
- **Odoo**: Rechnungserstellung via XML-RPC API
- **MS-Datenbank**: Integration für nächtliche Batch-Jobs (geplant)

---

## 🚀 Quick Start (Standalone-Test)

### 1. Installation

```bash
# Python Dependencies installieren
pip install -r requirements.txt

# Oder nur ReportLab für Standalone-Test
pip install reportlab
```

### 2. Test-Daten generieren

```bash
# Generiert 10.000 Kunden-Datensätze in customers.csv
python generate_test_customers.py
```

**Ausgabe:**
- `customers.csv` (~1.5 MB)
- Felder: customer_id, name, email, address, tax_id, etc.

### 3. Rechnungen erstellen (Standalone)

```bash
# Erstellt 10.000 PDF-Rechnungen
python invoice_generator_standalone.py --count 10000

# Mit benutzerdefinierten Parametern
python invoice_generator_standalone.py \
  --customers customers.csv \
  --count 10000 \
  --output invoices \
  --service "Monatliche Gebühr" \
  --price 49.99
```

**Ausgabe:**
- `invoices/` Verzeichnis mit 10.000 PDFs
- Performance-Statistiken in der Console

---

## 📈 Erwartete Performance

### Standalone (ReportLab)

| Hardware | Rechnungen/s | Zeit für 10.000 |
|----------|-------------|-----------------|
| Laptop (i5) | 50-100 | 1.7-3.3 min |
| Workstation (i7/Ryzen) | 100-200 | 0.8-1.7 min |
| Server (Xeon) | 200-500+ | 0.3-0.8 min |

**Faktoren:**
- CPU-Geschwindigkeit (PDF-Generierung ist CPU-intensiv)
- Festplatten-Geschwindigkeit (SSD vs. HDD)
- RAM (für Batch-Processing)

### Odoo (XML-RPC)

| Setup | Rechnungen/s | Zeit für 10.000 |
|-------|-------------|-----------------|
| Lokal (localhost) | 5-10 | 16-33 min |
| LAN-Server | 3-7 | 23-55 min |
| Remote (Internet) | 1-3 | 55-166 min |

**Faktoren:**
- Netzwerk-Latenz (größter Faktor!)
- Odoo-Server-Performance
- Datenbank-Geschwindigkeit (PostgreSQL)
- Anzahl gleichzeitiger Nutzer

**Optimierungen:**
- Batch-Create nutzen (mehrere Rechnungen pro API-Call)
- Direkte Datenbank-Operationen (wenn möglich)
- Multi-Threading/Async-Processing

---

## 🔧 Verwendung mit Odoo

### Voraussetzungen

- Odoo-Installation (Community oder Enterprise)
- API-Zugriff aktiviert
- Admin-Credentials

### Test-Lauf (10 Rechnungen)

```bash
python invoice_generator_odoo.py \
  --url http://localhost:8069 \
  --db odoo_db \
  --user admin \
  --password admin \
  --count 10 \
  --service "Test-Leistung"
```

### Production-Lauf (10.000 Rechnungen)

```bash
# ⚠️ WARNUNG: Erstellt echte Rechnungen!
python invoice_generator_odoo.py \
  --url http://localhost:8069 \
  --db odoo_db \
  --user admin \
  --password admin \
  --count 10000
```

**Hinweis:** Für große Mengen empfiehlt sich:
1. Test-Datenbank verwenden
2. Backup vorher erstellen
3. Batch-Processing implementieren

---

## 🗄️ MS-Datenbank-Integration (Geplant)

### Nächtlicher Batch-Job

Siehe `mssql_invoice_job.py` für ein Beispiel, wie:
1. Stammdaten aus MS-Datenbank geladen werden
2. Neue Rechnungen identifiziert werden
3. Automatisch Rechnungen erstellt werden

### Setup

```bash
# Windows (Microsoft ODBC Driver)
pip install pyodbc

# Linux/Mac
pip install pymssql
```

### Konfiguration

```python
# MS SQL Server Connection
server = 'your-server.database.windows.net'
database = 'your-database'
username = 'your-username'
password = 'your-password'

# Query für neue Rechnungen
query = """
SELECT customer_id, service_name, amount
FROM pending_invoices
WHERE invoice_created = 0
"""
```

### Cron-Job (Linux)

```bash
# Täglich um 2 Uhr nachts
0 2 * * * /usr/bin/python3 /path/to/mssql_invoice_job.py
```

---

## 📂 Dateien

| Datei | Beschreibung |
|-------|--------------|
| `generate_test_customers.py` | Generiert Test-Stammdaten (CSV) |
| `invoice_generator_standalone.py` | PDF-Rechnungen ohne Datenbank |
| `invoice_generator_odoo.py` | Odoo XML-RPC Integration |
| `mssql_invoice_job.py` | MS-Datenbank Batch-Job (Beispiel) |
| `requirements.txt` | Python Dependencies |
| `README.md` | Diese Datei |

---

## 🎯 Parameter

### Kunden-Generator

```bash
python generate_test_customers.py --help
```

**Optionen:**
- `--count`: Anzahl Kunden (default: 10000)
- `--output`: Ausgabe-Datei (default: customers.csv)

### Rechnungs-Generator (Standalone)

```bash
python invoice_generator_standalone.py --help
```

**Optionen:**
- `--customers`: Stammdaten-Datei (default: customers.csv)
- `--count`: Anzahl Rechnungen (default: 10000)
- `--output`: Ausgabe-Verzeichnis (default: invoices/)
- `--service`: Leistungsname (default: "Standardleistung")
- `--price`: Preis in EUR (default: 99.99)

### Rechnungs-Generator (Odoo)

```bash
python invoice_generator_odoo.py --help
```

**Optionen:**
- `--url`: Odoo URL (required)
- `--db`: Datenbank-Name (required)
- `--user`: Username (required)
- `--password`: Password (required)
- `--customers`: Stammdaten-Datei
- `--count`: Anzahl Rechnungen
- `--service`: Leistungsname
- `--price`: Preis in EUR

---

## 🔍 Performance-Analyse

### Messwerte

Das Tool misst automatisch:
- ✓ Anzahl erstellter Rechnungen
- ✓ Anzahl Fehler
- ✓ Gesamtdauer (Sekunden/Minuten)
- ✓ Durchsatz (Rechnungen/Sekunde)
- ✓ Dateigröße (total + durchschnittlich)

### Beispiel-Ausgabe

```
============================================================
ERGEBNIS
============================================================
✓ Rechnungen erstellt:  10,000
✗ Fehler:                0
⏱  Gesamtdauer:          125.34s (2.1 min)
⚡ Durchsatz:            79.8 Rechnungen/s
📁 Ausgabe:              invoices/
💾 Gesamtgröße:          89.4 MB
   Durchschnitt/Datei:   9.2 KB
============================================================

PERFORMANCE-BEWERTUNG:
  🚀 EXCELLENT - Sehr schnell!
```

---

## 🛠️ Optimierungen

### Standalone-PDF

**Aktuelle Optimierungen:**
- Minimale PDF-Struktur (keine Bilder/Logos)
- Batch-Datei-Operationen
- Fortschrittsanzeige nur alle 100 Rechnungen

**Mögliche Verbesserungen:**
- Multi-Threading (4-8 Threads)
- PDF-Template-Caching
- RAM-Disk für Output
- PDF/A-Kompression

### Odoo

**Aktuelle Optimierungen:**
- Einzelne API-Calls (baseline)
- Partner-Caching (existierende Kunden)

**Mögliche Verbesserungen:**
- Batch-Create (create_multi)
- Direkte PostgreSQL-Inserts (bypass Odoo ORM)
- Async XML-RPC (asyncio)
- Server-seitiges Script (direkter DB-Zugriff)

---

## 🐛 Troubleshooting

### "ReportLab nicht installiert"

```bash
pip install reportlab
```

### "Odoo Authentifizierung fehlgeschlagen"

- Prüfe URL, DB-Name, Username, Password
- Prüfe ob API-Zugriff aktiviert ist
- Teste mit Odoo Web-UI ob Login funktioniert

### "Zu langsam"

**Standalone:**
- SSD verwenden (nicht HDD)
- Mehr CPU-Cores nutzen (Multi-Threading)
- Output auf RAM-Disk schreiben

**Odoo:**
- Lokalen Server nutzen (nicht remote)
- Direkte DB-Operationen erwägen
- Batch-Processing implementieren

---

## 📚 Nächste Schritte

1. ✅ Standalone-Test durchführen
2. ✅ Performance-Ergebnisse analysieren
3. ⏳ MS-Datenbank-Anbindung implementieren
4. ⏳ Nächtlichen Cron-Job einrichten
5. ⏳ Odoo-Integration (falls gewünscht)
6. ⏳ Email-Versand der Rechnungen (optional)

---

## 📞 Support

Bei Fragen oder Problemen:
- Prüfe die Console-Ausgabe (detaillierte Fehlermeldungen)
- Teste mit weniger Rechnungen (z.B. 10 statt 10.000)
- Prüfe Festplatten-Speicherplatz (10.000 PDFs ≈ 90-150 MB)

---

**Status**: ✅ Ready for Testing
**Last Updated**: 2025-11-13
