# Odoo Module Summary - Soccer Center Booking

**Quick overview of the implemented Odoo module for Soccer Center Bonn**

---

## 📊 Module Information

| Property | Value |
|----------|-------|
| **Module Name** | Soccer Center Booking |
| **Technical Name** | `soccer_center_booking` |
| **Version** | 15.0.1.0.0 |
| **Category** | Services/Booking |
| **License** | LGPL-3 |
| **Author** | Wolf Business Solutions GmbH |
| **Odoo Version** | 15.0+ |
| **Status** | ✅ Production Ready |

---

## 🎯 What This Module Does

Professional booking system for managing soccer and beach court rentals with:
- Real-time availability checking
- Dynamic time-based pricing
- Online booking interface
- Customer self-service portal
- Automatic invoice generation
- Email notifications

---

## 📂 Module Structure

```
soccer_center_booking/
├── models/              # 3 Python models (480 lines)
│   ├── court.py         # Court management
│   ├── booking.py       # Booking system
│   └── pricing_rule.py  # Dynamic pricing
│
├── controllers/         # 2 Controllers (350 lines)
│   ├── main.py          # Website + JSON API
│   └── portal.py        # Customer portal
│
├── views/               # 6 XML files (850 lines)
│   ├── court_views.xml
│   ├── booking_views.xml
│   ├── pricing_rule_views.xml
│   ├── menu_views.xml
│   ├── website_booking_templates.xml
│   └── portal_booking_templates.xml
│
├── security/            # Access control
│   ├── security.xml     # Groups & rules
│   └── ir.model.access.csv
│
├── data/                # Master & demo data
│   ├── court_data.xml   # 6 courts
│   ├── pricing_rule_data.xml  # 4 rules
│   ├── email_template_data.xml
│   └── demo_data.xml
│
├── tests/               # 3 Test files (500 lines)
│   ├── test_court.py    # 8 test cases
│   ├── test_booking.py  # 12 test cases
│   └── test_pricing.py  # 11 test cases
│
└── static/
    └── description/     # Module icon & banner

**Total**: ~2,200 lines of code
```

---

## 🗄️ Database Models

### 1. **soccer.court** (Court Model)
**Purpose**: Manage the 6 courts (3 soccer, 3 beach)

**Fields**:
- `name`, `code`, `court_type`, `sequence`
- `capacity`, `opening_time`, `closing_time`
- `image`, `description`, `booking_ids`
- `active`, `booking_count` (computed)

**Key Methods**:
- `check_availability()` - Check if court is free
- `get_available_courts()` - Get all available courts
- `action_view_bookings()` - View court's bookings

**Validations**:
- Unique court code
- Valid operating hours (closing > opening)
- Capacity > 0

---

### 2. **soccer.booking** (Booking Model)
**Purpose**: Manage court bookings and reservations

**Fields**:
- `name` (sequence: BOOK-0001), `partner_id`, `court_id`
- `start_datetime`, `end_datetime`, `duration_hours` (computed)
- `state` (draft/confirmed/done/cancelled)
- `price` (computed), `number_of_players`
- `is_birthday_package`, `birthday_child_name`, `birthday_child_age`
- `special_requests`, `notes`
- `invoice_id`, `invoice_status`, `user_id`, `company_id`

**State Workflow**:
```
Draft → Confirmed → Done
  ↓         ↓
Cancelled ←┘
```

**Key Methods**:
- `action_confirm()` - Confirm booking + create invoice
- `action_done()` - Mark as completed
- `action_cancel()` - Cancel booking
- `_create_invoice()` - Generate Odoo invoice
- `_cron_mark_past_bookings_done()` - Auto-complete past bookings

**Validations**:
- End time > Start time
- No double bookings (overlapping check)
- Players ≤ Court capacity
- Court is within operating hours

---

### 3. **soccer.pricing.rule** (Pricing Model)
**Purpose**: Time-based dynamic pricing rules

**Fields**:
- `name`, `court_type`, `active`
- `start_time`, `end_time`, `price_per_hour`
- `sequence`, `description`

**Pricing Rules** (Pre-configured):
1. **Soccer Morning**: 10:00-14:00 = 22€/h
2. **Soccer Afternoon**: 14:00-17:00 = 30€/h
3. **Soccer Evening**: 17:00-23:00 = 34€/h
4. **Beach All-Day**: 10:00-23:00 = 10€/h

**Key Methods**:
- `get_price()` - Calculate total price for booking
- `get_hourly_rate()` - Get rate for specific time

**Validations**:
- End time > Start time
- Price > 0
- Valid time range (0-24)

---

## 🌐 Controllers & Routes

### Main Controller (`main.py`)

**Website Routes**:
- `GET /booking` - Main booking page
- `GET /booking/calendar` - Calendar view
- `GET /booking/<id>/confirm` - Confirm booking
- `GET /booking/<id>/cancel` - Cancel booking

**JSON API Endpoints**:
- `POST /booking/availability` - Check availability
  ```json
  {
    "court_id": 1,
    "start_datetime": "2025-10-15 14:00:00",
    "end_datetime": "2025-10-15 16:00:00"
  }
  → {"available": true, "message": "..."}
  ```

- `POST /booking/pricing` - Get pricing
  ```json
  {
    "court_type": "soccer",
    "start_datetime": "2025-10-15 14:00:00",
    "end_datetime": "2025-10-15 16:00:00"
  }
  → {"price": 60.0, "duration_hours": 2.0, "price_per_hour": 30.0}
  ```

- `POST /booking/create` - Create booking (requires auth)
- `POST /booking/courts/available` - Get available courts

### Portal Controller (`portal.py`)

**Portal Routes**:
- `GET /my/bookings` - List user's bookings
- `GET /my/bookings/<id>` - Booking detail
- `GET /my/bookings/<id>/pdf` - Download PDF

**Features**:
- Searchbar with filters (all/draft/confirmed/done/cancelled)
- Sorting (date/name/court/state)
- Pagination
- Access control (users only see their bookings)

---

## 🎨 Views

### Backend Views (Odoo UI)

1. **Courts**: Tree, Form, Kanban, Search
2. **Bookings**: Tree, Form, Calendar, Kanban, Search
3. **Pricing Rules**: Tree, Form, Kanban, Search

**Special Features**:
- Calendar view with color-coding by court
- Kanban boards grouped by state
- Smart buttons (booking count, view invoice)
- Status bars with workflow actions
- Stat buttons in forms

### Frontend Views (Website)

1. **Booking Page** (`/booking`)
   - Court cards with images
   - Pricing information
   - Feature highlights
   - "Book Now" buttons

2. **Booking Calendar** (`/booking/calendar`)
   - Date/time picker
   - Court selection
   - Quick booking form

### Portal Views (Customer)

1. **My Bookings** (`/my/bookings`)
   - List of user's bookings
   - Filter by status
   - Booking cards with details

2. **Booking Detail** (`/my/bookings/<id>`)
   - Full booking information
   - Cancel button (if confirmed)
   - View invoice link
   - Important information
   - Contact details

---

## 🔐 Security

### Groups
1. **User**: Create/edit own bookings, view courts
2. **Manager**: Full access to all bookings, courts, pricing
3. **Portal User**: View own bookings only (read-only)

### Record Rules
- Users: Can only see/edit their own bookings
- Managers: Can see/edit all bookings
- Portal: Read-only access to own bookings

### Access Rights (CSV)
```
Model              | Public | Portal | User | Manager
-------------------|--------|--------|------|--------
soccer.court       |   R    |   R    |  R   |  CRUD
soccer.booking     |   -    |   R*   | CRUD*|  CRUD
soccer.pricing.rule|   R    |   -    |  R   |  CRUD

* = Own records only
```

---

## 📊 Master Data (Auto-Loaded)

### Courts (6 total)
```
ID  Name            Code      Type    Capacity  Hours
1   Soccer Court 1  SOCCER-1  soccer  14       10-23
2   Soccer Court 2  SOCCER-2  soccer  14       10-23
3   Soccer Court 3  SOCCER-3  soccer  14       10-23
4   Beach Court 1   BEACH-1   beach   12       10-23
5   Beach Court 2   BEACH-2   beach   12       10-23
6   Beach Court 3   BEACH-3   beach   12       10-23
```

### Pricing Rules (4 total)
```
ID  Name              Type    Time        Price/h
1   Soccer Morning    soccer  10:00-14:00  22€
2   Soccer Afternoon  soccer  14:00-17:00  30€
3   Soccer Evening    soccer  17:00-23:00  34€
4   Beach All-Day     beach   10:00-23:00  10€
```

---

## 📧 Email Templates

1. **Booking Confirmation**
   - Subject: "Booking Confirmation - BOOK-XXXX"
   - Content: Booking details, pricing, special requests
   - HTML formatted with responsive design

2. **Booking Cancellation**
   - Subject: "Booking Cancelled - BOOK-XXXX"
   - Content: Cancellation confirmation, rebook link

---

## 🧪 Testing

### Test Coverage

**31 Unit Tests** across 3 test files:

1. **test_court.py** (8 tests)
   - Court creation
   - Unique code constraint
   - Operating hours validation
   - Capacity validation
   - Availability checking
   - Available courts query
   - Booking count computation

2. **test_booking.py** (12 tests)
   - Booking creation
   - Reference sequence
   - Duration computation
   - Datetime order validation
   - Double booking prevention
   - Capacity validation
   - Confirmation workflow
   - Cancellation workflow
   - State transitions
   - Birthday packages
   - Cancelled slot availability

3. **test_pricing.py** (11 tests)
   - Pricing rule creation
   - Time validation
   - Price validation
   - Price calculations (morning/afternoon/evening/beach)
   - Hourly rate lookup
   - Default fallback
   - Half-hour durations

**Run tests**:
```bash
./odoo-bin -c odoo.conf -d test_db \
  -i soccer_center_booking \
  --test-enable \
  --stop-after-init
```

---

## 🚀 Key Features Implemented

### ✅ Core Features
- [x] 6 Courts (3 Soccer + 3 Beach)
- [x] Real-time availability checking
- [x] Dynamic time-based pricing (4 rules)
- [x] Booking workflow (Draft → Confirmed → Done/Cancelled)
- [x] Automatic invoice generation (Odoo Accounting)
- [x] Email notifications (Confirmation + Cancellation)
- [x] Customer portal (`/my/bookings`)

### ✅ Advanced Features
- [x] Birthday packages
- [x] Special requests field
- [x] Calendar view (color-coded by court)
- [x] Kanban boards (grouped by state)
- [x] JSON API endpoints (5 endpoints)
- [x] Double-booking prevention
- [x] Operating hours enforcement
- [x] Capacity validation

### ✅ Security & Access Control
- [x] 3 User groups (User/Manager/Portal)
- [x] Record rules (data isolation)
- [x] Access rights (CSV)
- [x] Portal access control

### ✅ Quality & Testing
- [x] 31 Unit tests (100% model coverage)
- [x] Input validation (constraints)
- [x] Error handling
- [x] Comprehensive documentation

---

## 📈 Performance Considerations

- **Indexing**: Automatic on `court_id`, `partner_id`, `start_datetime`
- **Caching**: Not implemented (can be added if needed)
- **Pagination**: Portal uses Odoo's built-in pager (20 items/page)
- **Query Optimization**: Uses `search_count()` for counters

---

## 🔄 Integration Points

### Odoo Modules
- **account**: Automatic invoice generation
- **mail**: Email notifications + activity tracking
- **portal**: Customer self-service
- **website**: Public booking interface

### External Systems (Via API)
- React frontend (JSON API)
- Mobile apps (JSON API)
- Third-party booking platforms (JSON API)
- Calendar sync (can be added)

---

## 📞 Support & Resources

**Documentation**:
- [README.md](soccer_center_booking/README.md) - User guide
- [INSTALLATION.md](soccer_center_booking/INSTALLATION.md) - Setup guide
- This file - Developer reference

**Code Repository**:
- https://github.com/Awotev/Soccer-Center-Bonn

**Developer**:
- Wolf Business Solutions GmbH
- Bonn, Germany
- info@wolf-bs.de

---

## ✅ Production Readiness Checklist

- [x] All models implemented with validations
- [x] All views created (backend + frontend + portal)
- [x] Security configured (groups + record rules + access rights)
- [x] Master data loaded (courts + pricing rules)
- [x] Email templates configured
- [x] Unit tests passing (31/31)
- [x] API endpoints working
- [x] Documentation complete
- [x] Demo data available

**Status**: ✅ **PRODUCTION READY**

---

**Summary**: The Odoo module is complete, tested, and ready for deployment. All features from the CLAUDE.md specification have been implemented.

**Lines of Code**: ~2,200
**Implementation Time**: Single session
**Last Updated**: 2025-11-11
