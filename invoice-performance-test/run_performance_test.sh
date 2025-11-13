#!/bin/bash
# Master-Script für Performance-Test
# Führt kompletten Test-Workflow aus

set -e  # Beende bei Fehler

echo "============================================================"
echo "RECHNUNGS-PERFORMANCE-TEST"
echo "============================================================"
echo ""

# Farben für Output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Konfiguration
COUNT=10000
OUTPUT_DIR="invoices"
CUSTOMERS_FILE="customers.csv"

# Parse Argumente
while [[ $# -gt 0 ]]; do
    case $1 in
        --count)
            COUNT="$2"
            shift 2
            ;;
        --output)
            OUTPUT_DIR="$2"
            shift 2
            ;;
        --quick)
            COUNT=100
            echo -e "${YELLOW}Quick-Test-Modus: Nur 100 Rechnungen${NC}"
            shift
            ;;
        --help)
            echo "Verwendung: ./run_performance_test.sh [optionen]"
            echo ""
            echo "Optionen:"
            echo "  --count N       Anzahl Rechnungen (default: 10000)"
            echo "  --output DIR    Ausgabe-Verzeichnis (default: invoices)"
            echo "  --quick         Quick-Test mit nur 100 Rechnungen"
            echo "  --help          Diese Hilfe anzeigen"
            exit 0
            ;;
        *)
            echo -e "${RED}Unbekannte Option: $1${NC}"
            exit 1
            ;;
    esac
done

echo "Konfiguration:"
echo "  - Anzahl Rechnungen: ${COUNT}"
echo "  - Ausgabe-Verzeichnis: ${OUTPUT_DIR}/"
echo "  - Kunden-Datei: ${CUSTOMERS_FILE}"
echo ""

# Schritt 1: Dependencies prüfen
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "SCHRITT 1: Dependencies prüfen"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python3 nicht gefunden!${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python3 gefunden: $(python3 --version)${NC}"

# ReportLab prüfen
if python3 -c "import reportlab" 2>/dev/null; then
    echo -e "${GREEN}✓ ReportLab installiert${NC}"
else
    echo -e "${YELLOW}⚠ ReportLab nicht gefunden. Installiere...${NC}"
    pip3 install reportlab
fi

echo ""

# Schritt 2: Test-Daten generieren
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "SCHRITT 2: Test-Daten generieren"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ -f "$CUSTOMERS_FILE" ]; then
    echo -e "${YELLOW}⚠ Datei ${CUSTOMERS_FILE} existiert bereits.${NC}"
    read -p "Neu generieren? (j/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Jj]$ ]]; then
        rm "$CUSTOMERS_FILE"
        python3 generate_test_customers.py
    else
        echo -e "${GREEN}✓ Verwende existierende Datei${NC}"
    fi
else
    python3 generate_test_customers.py
fi

echo ""

# Schritt 3: Rechnungen erstellen
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "SCHRITT 3: Rechnungen erstellen"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ -d "$OUTPUT_DIR" ]; then
    echo -e "${YELLOW}⚠ Verzeichnis ${OUTPUT_DIR}/ existiert bereits.${NC}"
    read -p "Löschen und neu erstellen? (j/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Jj]$ ]]; then
        rm -rf "$OUTPUT_DIR"
    fi
fi

# Performance-Test starten
START_TIME=$(date +%s)

python3 invoice_generator_standalone.py \
    --customers "$CUSTOMERS_FILE" \
    --count "$COUNT" \
    --output "$OUTPUT_DIR" \
    --service "Performance-Test-Leistung" \
    --price 99.99

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo ""

# Schritt 4: Ergebnisse zusammenfassen
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "ZUSAMMENFASSUNG"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Dateien zählen
FILE_COUNT=$(find "$OUTPUT_DIR" -type f | wc -l)
FOLDER_SIZE=$(du -sh "$OUTPUT_DIR" | cut -f1)

echo -e "${GREEN}✓ Test abgeschlossen!${NC}"
echo ""
echo "Ergebnisse:"
echo "  - Erstellt: ${FILE_COUNT} Dateien"
echo "  - Größe: ${FOLDER_SIZE}"
echo "  - Dauer: ${DURATION}s"
echo "  - Durchsatz: $(echo "scale=1; $FILE_COUNT / $DURATION" | bc) Rechnungen/s"
echo ""
echo "Ausgabe-Verzeichnis:"
echo "  ${OUTPUT_DIR}/"
echo ""

# Beispiel-Dateien zeigen
echo "Beispiel-Dateien (erste 5):"
ls -lh "$OUTPUT_DIR" | head -n 6
echo ""

echo -e "${GREEN}✓ Fertig!${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
