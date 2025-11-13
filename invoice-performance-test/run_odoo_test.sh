#!/bin/bash
# Odoo Performance-Test - Master Script
# Führt kompletten Workflow aus

set -e

# Farben
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

# Banner
echo -e "${BLUE}"
echo "============================================================"
echo "ODOO RECHNUNGS-PERFORMANCE-TEST"
echo "Custom CSV-Format | Kleinunternehmer-Support"
echo "============================================================"
echo -e "${NC}"

# Konfiguration
CUSTOMER_COUNT=10000
INVOICE_COUNT=10
CUSTOMER_FILE="customers_custom.csv"
ITEM_NAME="Monatliche Gebühr"
ITEM_TYPE="service"
PRICE="49.99"

# Odoo-Credentials (ANPASSEN!)
ODOO_URL="http://localhost:8069"
ODOO_DB="odoo_test"
ODOO_USER="admin"
ODOO_PASSWORD="admin"

# Parse Argumente
QUICK_TEST=false
FULL_TEST=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --quick)
            QUICK_TEST=true
            CUSTOMER_COUNT=100
            INVOICE_COUNT=10
            echo -e "${YELLOW}Quick-Test-Modus: 100 Kunden, 10 Rechnungen${NC}"
            shift
            ;;
        --full)
            FULL_TEST=true
            INVOICE_COUNT=10000
            echo -e "${YELLOW}Full-Test-Modus: 10.000 Rechnungen${NC}"
            shift
            ;;
        --url)
            ODOO_URL="$2"
            shift 2
            ;;
        --db)
            ODOO_DB="$2"
            shift 2
            ;;
        --user)
            ODOO_USER="$2"
            shift 2
            ;;
        --password)
            ODOO_PASSWORD="$2"
            shift 2
            ;;
        --help)
            echo "Verwendung: ./run_odoo_test.sh [optionen]"
            echo ""
            echo "Optionen:"
            echo "  --quick         Quick-Test (100 Kunden, 10 Rechnungen)"
            echo "  --full          Full-Test (10.000 Kunden, 10.000 Rechnungen)"
            echo "  --url URL       Odoo URL (default: http://localhost:8069)"
            echo "  --db NAME       Datenbank (default: odoo_test)"
            echo "  --user USER     Username (default: admin)"
            echo "  --password PWD  Password (default: admin)"
            echo "  --help          Diese Hilfe"
            echo ""
            echo "Beispiele:"
            echo "  ./run_odoo_test.sh --quick"
            echo "  ./run_odoo_test.sh --full --db odoo_prod"
            exit 0
            ;;
        *)
            echo -e "${RED}Unbekannte Option: $1${NC}"
            exit 1
            ;;
    esac
done

# Konfiguration anzeigen
echo "Konfiguration:"
echo "  Odoo URL:        $ODOO_URL"
echo "  Datenbank:       $ODOO_DB"
echo "  User:            $ODOO_USER"
echo "  Kunden:          $CUSTOMER_COUNT"
echo "  Rechnungen:      $INVOICE_COUNT"
echo "  Item:            $ITEM_NAME ($ITEM_TYPE)"
echo "  Preis:           ${PRICE}€"
echo ""

# Warnung bei Full-Test
if [ "$FULL_TEST" = true ]; then
    echo -e "${RED}⚠️  WARNUNG: Full-Test mit $INVOICE_COUNT Rechnungen!${NC}"
    echo -e "${RED}   Dies erstellt ECHTE Rechnungen in Odoo!${NC}"
    read -p "   Fortfahren? (ja/nein): " -r
    echo
    if [[ ! $REPLY =~ ^[Jj]a$ ]]; then
        echo "Abgebrochen."
        exit 0
    fi
fi

# ===== SCHRITT 1: Dependencies =====
echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}SCHRITT 1: Dependencies prüfen${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python3 nicht gefunden!${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python3: $(python3 --version)${NC}"

# ===== SCHRITT 2: Test-Kunden generieren =====
echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}SCHRITT 2: Test-Kunden generieren${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

if [ -f "$CUSTOMER_FILE" ]; then
    echo -e "${YELLOW}⚠ Datei ${CUSTOMER_FILE} existiert bereits.${NC}"

    if [ "$QUICK_TEST" = true ] || [ "$FULL_TEST" = true ]; then
        # Automatisch neu generieren im Test-Modus
        echo "Generiere neue Datei..."
        rm -f "$CUSTOMER_FILE"
        python3 generate_customers_custom.py --count "$CUSTOMER_COUNT"
    else
        read -p "Neu generieren? (j/n): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Jj]$ ]]; then
            rm -f "$CUSTOMER_FILE"
            python3 generate_customers_custom.py --count "$CUSTOMER_COUNT"
        else
            echo -e "${GREEN}✓ Verwende existierende Datei${NC}"
        fi
    fi
else
    python3 generate_customers_custom.py --count "$CUSTOMER_COUNT"
fi

# ===== SCHRITT 3: CSV validieren =====
echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}SCHRITT 3: CSV-Format validieren${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

python3 csv_parser_custom.py "$CUSTOMER_FILE"

# ===== SCHRITT 4: Rechnungen erstellen =====
echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}SCHRITT 4: Rechnungen in Odoo erstellen${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

python3 invoice_generator_odoo_v2.py \
    --url "$ODOO_URL" \
    --db "$ODOO_DB" \
    --user "$ODOO_USER" \
    --password "$ODOO_PASSWORD" \
    --customers "$CUSTOMER_FILE" \
    --count "$INVOICE_COUNT" \
    --item "$ITEM_NAME" \
    --type "$ITEM_TYPE" \
    --price "$PRICE"

# ===== FERTIG =====
echo -e "\n${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}✓ TEST ABGESCHLOSSEN!${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo "Nächste Schritte:"
echo "  1. Öffne Odoo: $ODOO_URL"
echo "  2. Gehe zu: Rechnungswesen → Kunden → Rechnungen"
echo "  3. Prüfe Kleinunternehmer (0% MwSt, §19 UStG Hinweis)"
echo "  4. Prüfe normale Kunden (19% MwSt)"
echo ""
