

# 🚀 Odoo Performance-Test - Anleitung

Test zur Erstellung von 10.000 Rechnungen in Odoo mit Kleinunternehmer-Support.

---

## 📋 Voraussetzungen

### 1. Odoo-Installation
- Odoo 19 (oder 17+) - Community oder Enterprise
- Laufende Odoo-Instanz
- API-Zugriff aktiviert
- Admin-Credentials

### 2. Python-Dependencies
```bash
pip3 install -r requirements.txt
```

---

## 🎯 Workflow (4 Schritte)

### **Schritt 1: Test-Kunden generieren**

```bash
# 10.000 Test-Kunden im Custom-Format erstellen
python3 generate_customers_custom.py

# Oder weniger für Quick-Test
python3 generate_customers_custom.py --count 100
```

**Ausgabe:**
- `customers_custom.csv` (Tab-separiert, 29 Felder)
- ~70% normale Kunden (19% MwSt)
- ~30% Kleinunternehmer (0% MwSt)

**Beispiel-Zeile prüfen:**
```bash
head -n 1 customers_custom.csv
```

---

### **Schritt 2: CSV-Datei validieren** (Optional)

```bash
# Parser testen
python3 csv_parser_custom.py customers_custom.csv
```

**Ausgabe:**
- Zeigt ersten Kunden-Datensatz
- Statistik (Kleinunternehmer-Anteil)
- Exportiert zu `customers_odoo.csv` (vereinfachtes Format)

---

### **Schritt 3: Odoo Test-Lauf (10 Rechnungen)**

```bash
python3 invoice_generator_odoo_v2.py \
  --url http://localhost:8069 \
  --db odoo_test \
  --user admin \
  --password admin \
  --customers customers_custom.csv \
  --count 10 \
  --item "Monatliche Gebühr" \
  --type service \
  --price 49.99
```

**⚠️ Wichtig:**
- Testet mit NUR 10 Rechnungen
- Prüft Odoo-Verbindung
- Erstellt Steuern (19%, 0%)
- Erstellt Produkt/Leistung

**Prüfen in Odoo:**
1. Öffne Odoo → Rechnungswesen → Kunden → Rechnungen
2. Prüfe 10 neue Rechnungen
3. Prüfe Kleinunternehmer (0% MwSt, Hinweistext)
4. Prüfe normale Kunden (19% MwSt)

---

### **Schritt 4: Full Test (10.000 Rechnungen)**

```bash
python3 invoice_generator_odoo_v2.py \
  --url http://localhost:8069 \
  --db odoo_production \
  --user admin \
  --password admin \
  --customers customers_custom.csv \
  --count 10000 \
  --item "Standardleistung 2025" \
  --type service \
  --price 99.99
```

**⚠️ WARNUNG:**
- Erstellt 10.000 ECHTE Rechnungen!
- Nutze Test-Datenbank!
- Backup vorher erstellen!
- Dauer: ~16-166 Minuten (abhängig von Netzwerk/Server)

**Bestätigung erforderlich:**
```
⚠️  WARNUNG: Du erstellst 10,000 echte Rechnungen in Odoo!
   Fortfahren? (ja/nein): ja
```

---

## 📊 Erwartete Performance

### Lokaler Odoo-Server (localhost)

| Hardware | Rechnungen/s | Zeit für 10.000 |
|----------|-------------|-----------------|
| Laptop | 3-7 | 23-55 min |
| Workstation | 5-10 | 16-33 min |
| Server | 8-15 | 11-20 min |

### Remote Odoo-Server (LAN/Internet)

| Verbindung | Rechnungen/s | Zeit für 10.000 |
|-----------|-------------|-----------------|
| LAN (Gigabit) | 3-7 | 23-55 min |
| Internet (schnell) | 2-5 | 33-83 min |
| Internet (langsam) | 1-3 | 55-166 min |

**Faktoren:**
- ✓ Netzwerk-Latenz (größter Faktor!)
- ✓ Odoo-Server-CPU
- ✓ PostgreSQL-Performance
- ✓ Anzahl gleichzeitiger Nutzer

---

## 🎨 Optionen

### Produkt vs. Leistung

```bash
# Leistung (Service)
--type service --item "Beratungsleistung"

# Produkt (Product)
--type product --item "Lizenzgebühr Software"
```

### Variable Preise

```bash
# Unterschiedliche Preise
--price 49.99   # Basis
--price 99.99   # Standard
--price 199.99  # Premium
```

### Weniger Rechnungen

```bash
--count 10      # Test-Lauf
--count 100     # Quick-Test
--count 1000    # Performance-Test
--count 10000   # Full-Test
```

---

## 🔍 Odoo-Nebenbuch prüfen

### Nach Test in Odoo:

1. **Rechnungen:**
   - Menü → Rechnungswesen → Kunden → Rechnungen
   - Filter: "Entwurf" oder "Gebucht"

2. **Kunden:**
   - Menü → Kontakte
   - Filter nach Kundennummer (Referenz)

3. **Kleinunternehmer:**
   - Rechnungen mit "§19 UStG" Hinweis
   - 0% Steuer-Zeile

4. **Normale Kunden:**
   - Rechnungen mit 19% MwSt
   - MwSt-Betrag sichtbar

5. **Statistik:**
   - Rechnungswesen → Berichte → Rechnungsanalyse
   - Filter nach Datum

---

## 📁 Dateien

### Input:
- `customers_custom.csv` - Test-Kunden (Tab-separiert)

### Output (in Odoo):
- 10.000 Rechnungen (res.partner + account.move)
- ~7.000 normale Rechnungen (19% MwSt)
- ~3.000 Kleinunternehmer (0% MwSt)
- 1 Produkt/Leistung (product.product)
- 2 Steuern (account.tax: 19%, 0%)

---

## 🐛 Troubleshooting

### "Authentifizierung fehlgeschlagen"

**Prüfe:**
- Odoo-URL korrekt? (http://localhost:8069)
- Datenbank-Name korrekt?
- Username/Password korrekt?
- API-Zugriff aktiviert? (Odoo → Einstellungen → Benutzer → API-Keys)

**Test:**
```bash
# Test-Verbindung
python3 -c "
import xmlrpc.client
common = xmlrpc.client.ServerProxy('http://localhost:8069/xmlrpc/2/common')
uid = common.authenticate('odoo_db', 'admin', 'admin', {})
print(f'User-ID: {uid}')
"
```

### "Rechnung konnte nicht gebucht werden"

**Mögliche Ursachen:**
- Fehlende Buchhaltungs-Konfiguration
- Fehlende Journale
- Fehlende Konten

**Lösung:**
- Rechnungen bleiben im "Entwurf"-Status
- Manuell in Odoo buchen: Rechnung öffnen → "Bestätigen"
- Oder: Accounting-Module richtig konfigurieren

### "Zu langsam"

**Optimierungen:**
1. **Lokaler Server:** Nutze localhost statt Remote
2. **Batch-Processing:** Für sehr große Mengen (siehe unten)
3. **Direkte DB:** PostgreSQL-Zugriff statt XML-RPC (fortgeschritten)

### "CSV-Format falsch"

**Prüfe:**
```bash
# Zeige erste Zeile
head -n 1 customers_custom.csv

# Zeige Feldanzahl
head -n 1 customers_custom.csv | awk '{print NF}' FS='\t'
# Sollte 29 sein!
```

---

## 🚀 Batch-Processing (Fortgeschritten)

Für sehr große Mengen (100.000+) empfiehlt sich:

### Option 1: Parallele Prozesse

```bash
# Split CSV in 10 Teile
split -l 1000 customers_custom.csv part_

# Parallel verarbeiten (10 Prozesse)
for file in part_*; do
  python3 invoice_generator_odoo_v2.py \
    --customers $file \
    --url http://localhost:8069 \
    ... &
done
wait
```

### Option 2: Direkte PostgreSQL-Inserts

```python
# Bypass Odoo ORM, direkt in DB schreiben
import psycopg2
conn = psycopg2.connect(...)
# INSERT INTO account_move ...
```

**Performance:** 100-1000x schneller!

---

## 📊 Beispiel-Ausgabe

```
============================================================
ODOO RECHNUNGS-GENERIERUNG V2
============================================================
Odoo URL: http://localhost:8069
Datenbank: odoo_test
Item: Monatliche Gebühr
Typ: service
Preis: 49.99€
============================================================

Parse CSV-Datei...
  ✓ 10,000 Kunden geladen

Erstelle/Suche Produkt...
  ✓ Service erstellt: Monatliche Gebühr (49.99€)
  ✓ Produkt-ID: 42

Prüfe Steuern...
  ✓ Steuer erstellt: MwSt 19%
  ✓ Steuer erstellt: Kleinunternehmer (0%)
  ✓ Steuern bereit

Erstelle Rechnungen...
============================================================

  10/10,000 | 5.23 Rechnungen/s | verbleibend: ~1912s
  20/10,000 | 5.45 Rechnungen/s | verbleibend: ~1831s
  ...
  10,000/10,000 | 6.12 Rechnungen/s | verbleibend: 0s

============================================================
ERGEBNIS
============================================================
✓ Rechnungen erstellt:      10,000
  - Normal (19% MwSt):      7,023
  - Kleinunternehmer (0%):  2,977
✗ Fehler:                    0
⏱  Gesamtdauer:              1634.2s (27.2 min)
⚡ Durchsatz:                6.12 Rechnungen/s
============================================================

PERFORMANCE-BEWERTUNG:
  ✓ GUT - Akzeptable Geschwindigkeit
```

---

## 📞 Nächste Schritte

1. ✅ Test-Lauf mit 10 Rechnungen
2. ✅ Odoo-Ansicht prüfen (Kleinunternehmer vs. Normal)
3. ✅ Backup erstellen
4. ⏳ Full-Test mit 10.000 Rechnungen
5. ⏳ Performance-Ergebnisse analysieren
6. ⏳ Für Production anpassen

---

**Viel Erfolg! 🚀**

Bei Fragen oder Problemen:
- Prüfe Log-Output (detaillierte Fehlermeldungen)
- Teste mit weniger Rechnungen (--count 10)
- Prüfe Odoo-Verbindung (siehe Troubleshooting)
