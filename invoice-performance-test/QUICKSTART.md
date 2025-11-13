# ⚡ Quick Start - Rechnungs-Performance-Test

## 🎯 Ziel
Test: **Wie schnell können 10.000 Rechnungen erstellt werden?**

**Zwei Modi:**
- **Standalone:** PDF-Rechnungen (ohne Datenbank)
- **Odoo:** Echte Rechnungen in Odoo (mit Kleinunternehmer-Support)

---

## 🚀 Option A: Odoo-Test (Empfohlen für Production)

### Quick Start (10 Rechnungen):

```bash
cd /home/user/Soccer-Center-Bonn/invoice-performance-test

# 1-Click: Generiert Kunden + erstellt Rechnungen in Odoo
./run_odoo_test.sh --quick \
  --url http://localhost:8069 \
  --db odoo_test \
  --user admin \
  --password admin
```

**Was passiert:**
1. ✓ Generiert 100 Test-Kunden (70% normal, 30% Kleinunternehmer)
2. ✓ Erstellt 10 Rechnungen in Odoo
3. ✓ Kleinunternehmer = 0% MwSt + §19 UStG Hinweis
4. ✓ Normale Kunden = 19% MwSt

**Full-Test (10.000 Rechnungen):**
```bash
./run_odoo_test.sh --full \
  --url http://localhost:8069 \
  --db odoo_production \
  --user admin \
  --password admin
```

⚠️ Erstellt echte Rechnungen! Test-DB verwenden!

**Siehe:** `RUN_ODOO_TEST.md` für Details

---

## 🚀 Option B: Standalone PDF-Test (Ohne Datenbank)

### Single-Command Test:

```bash
cd /home/user/Soccer-Center-Bonn/invoice-performance-test
./run_performance_test.sh
```

**Was passiert:**
1. ✓ Prüft Dependencies (Python3, ReportLab)
2. ✓ Generiert 10.000 Test-Kunden
3. ✓ Erstellt 10.000 PDF-Rechnungen
4. ✓ Zeigt Performance-Statistiken

**Quick-Test (nur 100 Rechnungen):**
```bash
./run_performance_test.sh --quick
```

---

## 🔧 Option 2: Manuelle Schritte

### Schritt 1: Dependencies installieren

```bash
pip3 install reportlab
```

### Schritt 2: Test-Kunden generieren

```bash
python3 generate_test_customers.py
```

**Ausgabe:** `customers.csv` (10.000 Kunden, ~1.5 MB)

### Schritt 3: Rechnungen erstellen

```bash
python3 invoice_generator_standalone.py --count 10000
```

**Ausgabe:** `invoices/` (10.000 PDFs, ~90-150 MB)

---

## 📊 Erwartete Performance

### Typische Ergebnisse:

| Hardware | Rechnungen/s | Zeit für 10.000 |
|----------|-------------|-----------------|
| 💻 Laptop (i5) | 50-100 | 1.7-3.3 min |
| 🖥️ Workstation (i7) | 100-200 | 0.8-1.7 min |
| 🏢 Server (Xeon) | 200-500+ | 0.3-0.8 min |

---

## 📁 Ausgabe-Dateien

Nach dem Test findest du:

```
invoice-performance-test/
├── customers.csv              # 10.000 Test-Kunden
├── invoices/                  # 10.000 PDF-Rechnungen
│   ├── invoice_RE2025000001.pdf
│   ├── invoice_RE2025000002.pdf
│   └── ...
└── logs/                      # Log-Dateien (falls MS SQL verwendet)
```

---

## 🎨 Beispiel-Ausgabe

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

## 🔧 Anpassungen

### Weniger Rechnungen testen:

```bash
python3 invoice_generator_standalone.py --count 100
```

### Anderen Leistungsnamen:

```bash
python3 invoice_generator_standalone.py \
  --service "Monatliche Gebühr" \
  --price 49.99
```

### Anderes Ausgabe-Verzeichnis:

```bash
python3 invoice_generator_standalone.py \
  --output meine_rechnungen
```

---

## 🗄️ Odoo-Test

Falls du Odoo nutzen möchtest:

```bash
python3 invoice_generator_odoo.py \
  --url http://localhost:8069 \
  --db odoo_db \
  --user admin \
  --password admin \
  --count 10
```

**⚠️ WARNUNG:** Erstellt echte Rechnungen in Odoo!

---

## 🔍 Nächste Schritte

### 1. Performance-Test durchführen
```bash
./run_performance_test.sh
```

### 2. Ergebnisse analysieren
- Wie viele Rechnungen/Sekunde?
- Wie lange für 10.000 Rechnungen?
- Reicht die Performance für deine Anforderungen?

### 3. MS-Datenbank-Integration (optional)
Siehe `mssql_invoice_job.py` für:
- Nächtliche Batch-Jobs
- Stammdaten-Synchronisation
- Automatische Rechnungserstellung

---

## 📞 Hilfe

### Script läuft nicht?

```bash
# Python-Version prüfen
python3 --version

# Dependencies installieren
pip3 install -r requirements.txt

# Berechtigungen prüfen
chmod +x run_performance_test.sh
```

### Zu langsam?

- ✓ SSD statt HDD verwenden
- ✓ Weniger Rechnungen testen (z.B. 1.000)
- ✓ Output auf RAM-Disk schreiben
- ✓ Multi-Threading aktivieren (siehe README.md)

---

**Viel Erfolg beim Test! 🚀**
