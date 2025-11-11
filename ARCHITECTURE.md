# 🏗️ Soccer Center Bonn - Backend Architecture & Development Plan

## 📋 Projekt-Überblick

**Status**: Frontend Complete ✅ → Backend Planning Phase 🎯
**Datum**: 2025-10-09
**Version**: 1.0.0 (Architecture Document)

---

## 🎯 Business Requirements

### User Stories

#### 1. **Admin/Mitarbeiter** (High Priority)
- ✅ Muss sich in das System einloggen können
- ✅ Sieht **alle** Buchungen (Dashboard-View)
- ✅ Kann Buchungen bearbeiten/stornieren
- ✅ Kann Plätze **reservieren** (für Sportcamps, Wartung, Events)
- ✅ Reservierte Plätze sind für normale User nicht buchbar
- ✅ Kann neue Buchungen für Kunden anlegen (Telefon-Buchungen)
- ✅ Sieht Kunden-Informationen

#### 2. **Endkunde** (High Priority)
- ✅ Kommt via Link von https://soccer-center-bonn.de
- ✅ Muss sich beim ersten Besuch **registrieren**
- ✅ Kann sich danach jederzeit **anmelden**
- ✅ Sieht verfügbare Zeitslots
- ✅ Kann Plätze buchen
- ✅ Sieht eigene Buchungen
- ✅ Kann eigene Buchungen stornieren (mit Stornierungsfrist)

#### 3. **System** (Medium Priority)
- ✅ Verhindert Doppelbuchungen
- ✅ Prüft Verfügbarkeit in Echtzeit
- ✅ Sendet Bestätigungsmails
- ✅ Automatische Stornierungen bei Zahlungsausfall (optional)
- ✅ Logging aller Aktionen (Audit Trail)

---

## 🏗️ System-Architektur

### Technology Stack

#### **Frontend** (Bereits implementiert ✅)
```
React 18 + TypeScript
Pure CSS
date-fns
Development: Create React App
Port: 3002
```

#### **Backend** (Zu implementieren)
```
Runtime: Node.js 18+ LTS
Framework: Express.js
Language: TypeScript
API Style: RESTful API
Port: 3001 (Backend API)
```

#### **Datenbank** (Empfehlung)
```
Database: PostgreSQL 15+
Reason:
  - Bessere Performance als MySQL
  - JSON Support (für Metadata)
  - Kostenlos & Open Source
  - Hervorragend für Booking-Systeme
  - ACID-Compliant (wichtig für Buchungen!)
  - Bessere Constraints & Triggers

Alternative: MySQL 8+ (falls bereits Infrastruktur vorhanden)
```

#### **Authentication**
```
JWT (JSON Web Tokens)
bcrypt (Password Hashing)
Refresh Tokens (für bessere UX)
```

#### **Development Tools**
```
Git: Version Control
GitHub: Code Repository
Postman: API Testing
pgAdmin/DBeaver: Database Management
```

---

## 📊 Datenbank-Design (PostgreSQL)

### ER-Diagram (Konzeptionell)

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│   USERS     │────1:N──│   BOOKINGS   │──N:1────│   COURTS    │
└─────────────┘         └──────────────┘         └─────────────┘
      │                        │
      │                        │
      │                   ┌────────────┐
      └──────────1:N──────│  PAYMENTS  │
                          └────────────┘

┌─────────────────┐
│  RESERVATIONS   │ (Admin-only blocks)
└─────────────────┘
```

### Tabellen-Definitionen

#### 1. **users** (Kunden + Mitarbeiter)
```sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,

  -- Profile
  first_name VARCHAR(100) NOT NULL,
  last_name VARCHAR(100) NOT NULL,
  phone VARCHAR(20),

  -- Role-Based Access Control
  role VARCHAR(20) NOT NULL DEFAULT 'customer',
  -- 'customer', 'admin', 'staff'

  -- Status
  is_active BOOLEAN DEFAULT TRUE,
  email_verified BOOLEAN DEFAULT FALSE,

  -- Timestamps
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  last_login_at TIMESTAMP,

  -- Indexes
  INDEX idx_email (email),
  INDEX idx_role (role)
);
```

#### 2. **courts** (Plätze)
```sql
CREATE TABLE courts (
  id VARCHAR(20) PRIMARY KEY, -- 'soccer1', 'soccer2', 'beach1', etc.
  name VARCHAR(50) NOT NULL, -- 'Soccer Platz 1', etc.
  type VARCHAR(20) NOT NULL, -- 'soccer' or 'beach'

  -- Status
  is_active BOOLEAN DEFAULT TRUE,

  -- Pricing (Zeit-basiert)
  price_morning DECIMAL(5,2), -- 10:00-14:00
  price_afternoon DECIMAL(5,2), -- 14:00-17:00
  price_evening DECIMAL(5,2), -- 17:00-23:00

  -- Metadata
  description TEXT,
  capacity INT DEFAULT 10, -- Max. Spieler

  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

  INDEX idx_type (type),
  INDEX idx_active (is_active)
);

-- Initial Data
INSERT INTO courts VALUES
('soccer1', 'Soccer Platz 1', 'soccer', TRUE, 22.00, 30.00, 34.00, 'Kunstrasen', 10),
('soccer2', 'Soccer Platz 2', 'soccer', TRUE, 22.00, 30.00, 34.00, 'Kunstrasen', 10),
('soccer3', 'Soccer Platz 3', 'soccer', TRUE, 22.00, 30.00, 34.00, 'Kunstrasen', 10),
('beach1', 'Beach Platz 1', 'beach', TRUE, 10.00, 10.00, 10.00, 'Beachvolleyball', 8),
('beach2', 'Beach Platz 2', 'beach', TRUE, 10.00, 10.00, 10.00, 'Beachvolleyball', 8),
('beach3', 'Beach Platz 3', 'beach', TRUE, 10.00, 10.00, 10.00, 'Beachvolleyball', 8);
```

#### 3. **bookings** (Kundenbuchungen)
```sql
CREATE TABLE bookings (
  id SERIAL PRIMARY KEY,

  -- Relations
  user_id INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  court_id VARCHAR(20) NOT NULL REFERENCES courts(id),

  -- Booking Details
  booking_date DATE NOT NULL,
  start_time TIME NOT NULL,
  end_time TIME NOT NULL, -- Meist start_time + 30 Minuten

  -- Pricing
  price DECIMAL(6,2) NOT NULL,

  -- Status
  status VARCHAR(20) NOT NULL DEFAULT 'confirmed',
  -- 'pending', 'confirmed', 'cancelled', 'completed'

  -- Customer Info (denormalized for record-keeping)
  customer_name VARCHAR(200),
  customer_email VARCHAR(255),
  customer_phone VARCHAR(20),

  -- Notes
  notes TEXT,
  admin_notes TEXT, -- Nur für Admins sichtbar

  -- Timestamps
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  cancelled_at TIMESTAMP,
  cancelled_by INT REFERENCES users(id),

  -- Constraints
  CONSTRAINT unique_slot UNIQUE (court_id, booking_date, start_time),
  CONSTRAINT valid_time CHECK (end_time > start_time),

  -- Indexes
  INDEX idx_user (user_id),
  INDEX idx_court_date (court_id, booking_date),
  INDEX idx_status (status),
  INDEX idx_booking_date (booking_date)
);
```

#### 4. **reservations** (Admin-Blockierungen)
```sql
CREATE TABLE reservations (
  id SERIAL PRIMARY KEY,

  -- Relations
  court_id VARCHAR(20) NOT NULL REFERENCES courts(id),
  created_by INT NOT NULL REFERENCES users(id), -- Admin/Staff

  -- Reservation Details
  reservation_date DATE NOT NULL,
  start_time TIME NOT NULL,
  end_time TIME NOT NULL,

  -- Purpose
  reason VARCHAR(255) NOT NULL, -- 'Sportcamp', 'Wartung', 'Event', etc.
  description TEXT,

  -- Status
  is_active BOOLEAN DEFAULT TRUE,

  -- Timestamps
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

  -- Constraints
  CONSTRAINT valid_reservation_time CHECK (end_time > start_time),

  -- Indexes
  INDEX idx_court_reservation_date (court_id, reservation_date),
  INDEX idx_active (is_active)
);
```

#### 5. **audit_log** (Sicherheit & Nachvollziehbarkeit)
```sql
CREATE TABLE audit_log (
  id SERIAL PRIMARY KEY,

  -- Who
  user_id INT REFERENCES users(id),
  user_email VARCHAR(255),
  user_role VARCHAR(20),

  -- What
  action VARCHAR(50) NOT NULL, -- 'login', 'create_booking', 'cancel_booking', etc.
  entity_type VARCHAR(50), -- 'booking', 'user', 'reservation'
  entity_id INT,

  -- Details
  details JSONB, -- Flexible für zusätzliche Daten
  ip_address VARCHAR(45),
  user_agent TEXT,

  -- When
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

  INDEX idx_user (user_id),
  INDEX idx_action (action),
  INDEX idx_created_at (created_at)
);
```

---

## 🔐 Security Architecture

### 1. **Authentication Flow**

#### Registration
```
1. User → POST /api/auth/register
   { email, password, firstName, lastName, phone }
2. Backend:
   - Validate input (Zod schema)
   - Check email not exists
   - Hash password (bcrypt, salt rounds: 12)
   - Create user with role='customer'
   - Send verification email (optional)
3. Response: User created, please login
```

#### Login
```
1. User → POST /api/auth/login
   { email, password }
2. Backend:
   - Find user by email
   - Compare password hash
   - Generate JWT Access Token (expires: 15min)
   - Generate Refresh Token (expires: 7 days)
   - Log login in audit_log
3. Response:
   { accessToken, refreshToken, user: { id, email, role, firstName } }
```

#### Token Refresh
```
1. User → POST /api/auth/refresh
   { refreshToken }
2. Backend:
   - Verify refresh token
   - Generate new access token
3. Response: { accessToken }
```

### 2. **Authorization (Role-Based)**

```javascript
// Middleware: authMiddleware.ts
const roles = {
  CUSTOMER: 'customer',
  STAFF: 'staff',
  ADMIN: 'admin'
};

// Route Protection
router.get('/admin/bookings',
  authenticate,
  authorize([roles.ADMIN, roles.STAFF]),
  getBookings
);
```

### 3. **Security Best Practices**

✅ **Password Security**
- bcrypt with salt rounds: 12
- Min. 8 characters, 1 uppercase, 1 number
- No password in responses

✅ **JWT Security**
- Access Token: 15 minutes
- Refresh Token: 7 days, HttpOnly cookie
- Secret stored in .env
- Token rotation on refresh

✅ **Input Validation**
- Zod/Joi schema validation
- SQL Injection prevention (Parameterized queries)
- XSS protection (sanitize inputs)

✅ **Rate Limiting**
- Login: 5 attempts / 15 minutes
- API calls: 100 requests / 15 minutes / IP
- express-rate-limit

✅ **HTTPS**
- Production: HTTPS only
- Secure cookies
- HSTS headers

✅ **CORS**
- Whitelist: https://soccer-center-bonn.de
- Credentials allowed
- No wildcard (*)

✅ **Audit Trail**
- All sensitive actions logged
- IP + User Agent tracking
- 90-day retention

---

## 📡 API Design (RESTful)

### Base URL
```
Development: http://localhost:3001/api
Production: https://api.soccer-center-bonn.de/api
```

### Endpoints Overview

#### **Authentication** (`/api/auth`)
```
POST   /auth/register          Public
POST   /auth/login             Public
POST   /auth/refresh           Public
POST   /auth/logout            Authenticated
GET    /auth/me                Authenticated
POST   /auth/forgot-password   Public
POST   /auth/reset-password    Public
```

#### **Courts** (`/api/courts`)
```
GET    /courts                 Public
GET    /courts/:id             Public
GET    /courts/:id/availability?date=YYYY-MM-DD  Public
POST   /courts                 Admin only
PUT    /courts/:id             Admin only
DELETE /courts/:id             Admin only
```

#### **Bookings** (`/api/bookings`)
```
GET    /bookings               Authenticated (own bookings)
GET    /bookings/:id           Authenticated (own) / Admin (all)
POST   /bookings               Authenticated
PUT    /bookings/:id           Authenticated (own) / Admin (all)
DELETE /bookings/:id           Authenticated (own) / Admin (all)

Admin-only:
GET    /bookings/all           Admin/Staff (all bookings)
GET    /bookings/date/:date    Admin/Staff (bookings per date)
```

#### **Reservations** (`/api/reservations`)
```
GET    /reservations           Admin/Staff
GET    /reservations/:id       Admin/Staff
POST   /reservations           Admin/Staff
PUT    /reservations/:id       Admin/Staff
DELETE /reservations/:id       Admin/Staff
```

#### **Admin** (`/api/admin`)
```
GET    /admin/dashboard        Admin/Staff (statistics)
GET    /admin/users            Admin (user management)
PUT    /admin/users/:id        Admin (update user role)
GET    /admin/audit-log        Admin (view logs)
```

### Example Endpoints (Detailed)

#### **POST /api/bookings** (Create Booking)
```javascript
// Request
{
  "courtId": "soccer1",
  "bookingDate": "2025-10-15",
  "startTime": "18:00",
  "endTime": "18:30",
  "notes": "Geburtstagsfeier"
}

// Response (201 Created)
{
  "success": true,
  "data": {
    "id": 123,
    "courtId": "soccer1",
    "courtName": "Soccer Platz 1",
    "bookingDate": "2025-10-15",
    "startTime": "18:00",
    "endTime": "18:30",
    "price": 34.00,
    "status": "confirmed",
    "createdAt": "2025-10-09T14:30:00Z"
  },
  "message": "Buchung erfolgreich erstellt"
}

// Error (409 Conflict)
{
  "success": false,
  "error": {
    "code": "SLOT_ALREADY_BOOKED",
    "message": "Dieser Zeitslot ist bereits gebucht"
  }
}
```

#### **GET /api/courts/:id/availability**
```javascript
// Request
GET /api/courts/soccer1/availability?date=2025-10-15

// Response (200 OK)
{
  "success": true,
  "data": {
    "courtId": "soccer1",
    "date": "2025-10-15",
    "availability": [
      {
        "startTime": "10:00",
        "endTime": "10:30",
        "isAvailable": true,
        "price": 22.00
      },
      {
        "startTime": "18:00",
        "endTime": "18:30",
        "isAvailable": false,
        "price": 34.00,
        "reason": "booked" // or "reserved"
      },
      // ... all time slots
    ]
  }
}
```

---

## 🔄 Git Workflow (Basierend auf Wolf-BS-Website)

### Repository Setup
```bash
# Repository erstellen
cd C:\Claude-Enterprise-IDE\wbs_forge\projects\soccer-center-bonn
git init
git remote add origin https://github.com/Awotev/soccer-center-bonn.git

# .gitignore
cat > .gitignore << EOF
# Dependencies
node_modules/
backend/node_modules/

# Environment
.env
backend/.env

# Build
build/
dist/
backend/dist/

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# Logs
*.log
npm-debug.log*
EOF
```

### Branch-Strategie
```
main        → Production (Auto-Deploy)
develop     → Development Branch
feature/*   → Feature Branches
bugfix/*    → Bug Fixes
hotfix/*    → Production Hotfixes
```

### Development Workflow
```bash
# 1. Feature starten
git checkout develop
git pull
git checkout -b feature/backend-auth

# 2. Entwickeln
# ... Code schreiben ...

# 3. Committen
git add .
git commit -m "Add: JWT Authentication mit bcrypt"

# 4. Pushen
git push -u origin feature/backend-auth

# 5. Merge in develop
git checkout develop
git merge feature/backend-auth
git push

# 6. Branch löschen
git branch -d feature/backend-auth
```

### Commit Message Format
```
<type>: <subject>

Types:
- Add:      Neue Features
- Fix:      Bugfixes
- Update:   Verbesserungen
- Refactor: Code-Umstrukturierung
- Security: Sicherheits-Updates
- Docs:     Dokumentation
- Test:     Tests

Beispiele:
Add: PostgreSQL Datenbank-Schema für Bookings
Fix: Doppelbuchung durch Race-Condition
Update: JWT Token Expiry auf 15 Minuten
Security: Rate-Limiting für Login-Endpoint
```

---

## 🤖 Zusammenarbeit: Claude + Lokale LLM

### Aufgabenteilung

#### **Lokale LLM** (Qwen, Llama, DeepSeek)
**Einfache, repetitive Tasks:**
- ✅ CRUD-Boilerplate generieren
- ✅ TypeScript Interfaces schreiben
- ✅ Einfache Validierungslogik
- ✅ Mock-Daten generieren
- ✅ Repetitive Tests schreiben
- ✅ Dokumentations-Updates
- ✅ Code-Formatierung
- ✅ Einfache Komponenten

#### **Claude**
**Komplexe, kritische Tasks:**
- ✅ Security-Implementation (JWT, bcrypt)
- ✅ Datenbank-Schema-Design
- ✅ Race-Condition-Handling (Doppelbuchungen)
- ✅ Architektur-Entscheidungen
- ✅ Error-Handling-Strategien
- ✅ Performance-Optimierung
- ✅ Code-Reviews
- ✅ Debugging komplexer Probleme
- ✅ Integration-Tests
- ✅ Deployment-Strategien

### Workflow-Beispiel

#### Szenario: Authentication-System implementieren

**Phase 1: Lokale LLM - Boilerplate**
```
Prompt: "Erstelle Express Router für /api/auth mit register, login, logout"
Output: Basis-Router-Struktur
```

**Phase 2: Claude - Security**
```
- bcrypt Password-Hashing
- JWT Token-Generierung
- Refresh-Token-Logik
- Input-Validierung
- Rate-Limiting
- Audit-Logging
```

**Phase 3: Lokale LLM - Tests**
```
Prompt: "Schreibe Unit-Tests für auth.controller"
Output: Basis-Tests
```

**Phase 4: Claude - Security-Tests**
```
- End-to-End-Tests
- Security-Audits
- Performance-Tests
```

### Empfohlene Tools

#### Lokale LLM Setup
```bash
# Option 1: Ollama (Einfach)
ollama pull qwen2.5-coder:14b
ollama pull deepseek-coder-v2:16b

# Option 2: LM Studio (GUI)
# lmstudio.ai

# Option 3: Continue.dev (VS Code Extension)
```

---

## 📦 Projekt-Struktur

```
soccer-center-bonn/
├── frontend/                    # React App (Port 3002) ✅
│   ├── src/
│   ├── public/
│   └── package.json
│
├── backend/                     # Node.js API (Port 3001) 🔄
│   ├── src/
│   │   ├── config/
│   │   │   ├── database.ts
│   │   │   └── env.ts
│   │   ├── middleware/
│   │   │   ├── auth.middleware.ts
│   │   │   ├── validation.middleware.ts
│   │   │   ├── error.middleware.ts
│   │   │   └── rateLimit.middleware.ts
│   │   ├── routes/
│   │   │   ├── auth.routes.ts
│   │   │   ├── courts.routes.ts
│   │   │   ├── bookings.routes.ts
│   │   │   ├── reservations.routes.ts
│   │   │   └── admin.routes.ts
│   │   ├── controllers/
│   │   ├── services/
│   │   ├── models/
│   │   ├── interfaces/
│   │   ├── utils/
│   │   ├── tests/
│   │   ├── app.ts
│   │   └── server.ts
│   ├── .env.example
│   ├── tsconfig.json
│   └── package.json
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   └── migrations/
│
├── docs/
│   ├── ARCHITECTURE.md          # Diese Datei
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── SECURITY.md
│
├── .gitignore
├── README.md
├── CLAUDE.md
└── UPDATE.md
```

---

## 🚀 Implementation Roadmap

### Phase 1: Backend Foundation (Week 1-2)
- ✅ Projekt-Struktur
- ✅ PostgreSQL-Schema
- ✅ Express-Setup
- ✅ Error-Handling

### Phase 2: Authentication (Week 2-3)
- ✅ User-Model
- ✅ bcrypt + JWT
- ✅ Role-Based Auth
- ✅ Rate-Limiting

### Phase 3: Booking Logic (Week 3-4)
- ✅ Court-Endpoints
- ✅ Booking-Endpoints
- ✅ Double-Booking-Prevention
- ✅ Transaction-Management

### Phase 4: Admin Features (Week 4-5)
- ✅ Dashboard
- ✅ Reservations
- ✅ User-Management
- ✅ Audit-Trail

### Phase 5: Frontend Integration (Week 5-6)
- ✅ API-Service-Layer
- ✅ Mock-Data-Replacement
- ✅ Token-Management
- ✅ Error-Handling

### Phase 6: Testing (Week 6-7)
- ✅ Unit-Tests
- ✅ Integration-Tests
- ✅ E2E-Tests
- ✅ Security-Audit

### Phase 7: Deployment (Week 7-8)
- ✅ Frontend: Vercel
- ✅ Backend: Railway
- ✅ CI/CD: GitHub Actions
- ✅ Monitoring: Sentry

---

## 📊 Deployment-Strategie

### Services

#### **Frontend**: Vercel
```
Branch: main → Auto-Deploy
URL: https://booking.soccer-center-bonn.de
Features: CDN, SSL, Auto-Deploy
```

#### **Backend**: Railway
```
Service: Node.js + PostgreSQL
Cost: $5/month
Features: Auto-Deploy, SSL, Monitoring
```

### Environment Variables

```bash
# Backend .env (Production)
NODE_ENV=production
PORT=3001
DATABASE_URL=postgresql://user:pass@host:5432/soccer_center
JWT_SECRET=<64-char-random>
JWT_EXPIRES_IN=15m
REFRESH_TOKEN_SECRET=<64-char-random>
REFRESH_TOKEN_EXPIRES_IN=7d
FRONTEND_URL=https://booking.soccer-center-bonn.de
RATE_LIMIT_WINDOW_MS=900000
RATE_LIMIT_MAX_REQUESTS=100
```

### CI/CD Pipeline

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
      - run: cd backend && npm ci && npm test
      - run: cd frontend && npm ci && npm test

  deploy-backend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to Railway
        uses: railway/railway-deploy@v1

  deploy-frontend:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to Vercel
        uses: vercel/vercel-action@v1
```

---

## 📝 Nächste Schritte

### Sofort
- [ ] **Entscheidung**: PostgreSQL oder MySQL?
- [ ] **Repository**: GitHub-Repo erstellen
- [ ] **Lokale LLM**: Setup (Ollama/LM Studio)
- [ ] **PostgreSQL**: Lokal installieren
- [ ] **Review**: Mit Alexander besprechen

### Phase 1 Start
- [ ] Backend-Projekt initialisieren
- [ ] Datenbank-Schema erstellen
- [ ] Git-Workflow aufsetzen
- [ ] Feature-Branch: `feature/backend-setup`

---

## 📞 Offene Fragen

### An Alexander:
1. **Datenbank**: PostgreSQL oder MySQL?
2. **Hosting-Budget**: Railway $5/Monat OK?
3. **Email-Service**: Bestätigungsmails? (Phase 2)
4. **Payment**: PayPal/Stripe? (Phase 2)
5. **Stornierungsfrist**: Wie viele Stunden vorher?
6. **Admin-Accounts**: Wie viele Mitarbeiter?

### Technische Entscheidungen:
- ✅ Framework: Express.js
- ✅ Language: TypeScript
- ✅ Auth: JWT
- ✅ Database: PostgreSQL (empfohlen)
- ✅ Deployment: Railway + Vercel

---

**Erstellt**: 2025-10-09
**Version**: 1.0.0
**Status**: Ready for Review ✅

*Wolf Business Solutions GmbH*
*Soccer Center Bonn - Booking System*
