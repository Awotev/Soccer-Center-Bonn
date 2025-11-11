# Soccer Center Booking - Odoo Module

**Professional booking system for Soccer Center Bonn with 6 courts and dynamic pricing**

## 🎯 Overview

Soccer Center Booking is a complete Odoo module for managing court bookings at Soccer Center Bonn. It includes 6 courts (3 soccer, 3 beach), dynamic time-based pricing, online booking, customer portal, and automatic invoice generation.

## ✨ Features

### 🏟️ Court Management
- **6 Courts**: Soccer Courts 1-3 and Beach Courts 1-3
- Operating hours configuration (10:00-23:00)
- Court capacity management (12-14 players)
- Availability tracking with real-time checking
- Court-specific descriptions and images

### 📅 Booking System
- **Online Booking**: Real-time availability check
- **30-Minute Slots**: Flexible booking durations
- **Automatic Validation**: Prevents double-bookings
- **Email Notifications**: Confirmation and cancellation emails
- **Birthday Packages**: Special celebration services
- **Calendar View**: Visual booking calendar
- **Multiple Views**: Tree, Form, Calendar, Kanban

### 💰 Dynamic Pricing

**Soccer Courts:**
- Morning (10:00-14:00): 22€/hour
- Afternoon (14:00-17:00): 30€/hour
- Evening (17:00-23:00): 34€/hour

**Beach Courts:**
- All Day (10:00-23:00): 10€/hour (flat rate)

### 📊 Administration
- **Backend Management**: Full CRUD operations
- **Automatic Invoicing**: Odoo Accounting integration
- **Customer Portal**: `/my/bookings` - customers can view their bookings
- **Analytics & Reporting**: Booking statistics and revenue reports
- **Access Rights**: User/Manager roles with proper permissions

### 🔐 Security
- **User Groups**: User, Manager, Portal User
- **Record Rules**: Data isolation per user
- **Access Rights**: Granular permissions (CSV)
- **Portal Access**: Customers only see their own bookings

### 🌐 API Endpoints

JSON API for integration:
- `POST /booking/availability` - Check availability
- `POST /booking/check-availability` - Check specific slot
- `POST /booking/pricing` - Get pricing for time slot
- `POST /booking/create` - Create new booking (requires login)
- `POST /booking/courts/available` - Get available courts

## 📋 Requirements

- **Odoo**: Version 15.0 or higher (Community or Enterprise)
- **Python**: 3.8+
- **PostgreSQL**: 10+
- **Dependencies**: base, web, website, portal, account, mail

## 🚀 Installation

### Quick Install (3 Steps)

```bash
# 1. Copy module to addons directory
cp -r soccer_center_booking /path/to/odoo/addons/

# 2. Update apps list
./odoo-bin -c odoo.conf --update all --stop-after-init

# 3. Install module
# Odoo UI → Apps → Search "Soccer Center Booking" → Install
```

### Detailed Instructions

See [INSTALLATION.md](INSTALLATION.md) for complete installation guide including:
- Odoo configuration
- Module activation
- Initial data setup
- Testing procedures

## 📖 Usage

### For Administrators

1. **Configure Courts**
   - Navigate to: Soccer Booking → Configuration → Courts
   - Review the 6 pre-configured courts
   - Edit operating hours, capacity, descriptions as needed

2. **Set Pricing Rules**
   - Navigate to: Soccer Booking → Configuration → Pricing Rules
   - 4 pre-configured rules are loaded automatically
   - Add/edit rules as needed

3. **Manage Bookings**
   - Navigate to: Soccer Booking → Bookings → All Bookings
   - View upcoming/past bookings
   - Confirm, cancel, or mark bookings as done
   - View calendar and statistics

### For Customers (Portal Users)

1. **Make a Booking**
   - Visit: `/booking`
   - Select a court
   - Choose date and time
   - Confirm booking

2. **View My Bookings**
   - Visit: `/my/bookings`
   - See all your bookings
   - View booking details
   - Cancel upcoming bookings

3. **Receive Notifications**
   - Automatic confirmation email
   - Cancellation notifications
   - Booking reminders (optional)

## 🧪 Testing

Run unit tests:

```bash
# Run all tests
./odoo-bin -c odoo.conf -d test_db -i soccer_center_booking --test-enable --stop-after-init

# Run specific test class
./odoo-bin -c odoo.conf -d test_db --test-tags soccer_center_booking
```

Tests included:
- **test_court.py**: Court model tests (availability, validation)
- **test_booking.py**: Booking tests (creation, validation, workflow)
- **test_pricing.py**: Pricing rule tests (calculation, rules)

## 📁 Module Structure

```
soccer_center_booking/
├── __init__.py
├── __manifest__.py
├── README.md
├── INSTALLATION.md
│
├── models/
│   ├── __init__.py
│   ├── court.py           # Court model
│   ├── booking.py         # Booking model
│   └── pricing_rule.py    # Pricing rules
│
├── controllers/
│   ├── __init__.py
│   ├── main.py            # Website routes + API
│   └── portal.py          # Customer portal
│
├── views/
│   ├── court_views.xml
│   ├── booking_views.xml
│   ├── pricing_rule_views.xml
│   ├── menu_views.xml
│   ├── website_booking_templates.xml
│   └── portal_booking_templates.xml
│
├── security/
│   ├── security.xml       # Groups and record rules
│   └── ir.model.access.csv
│
├── data/
│   ├── court_data.xml     # 6 courts
│   ├── pricing_rule_data.xml  # 4 pricing rules
│   ├── email_template_data.xml
│   └── demo_data.xml      # Demo bookings
│
├── tests/
│   ├── __init__.py
│   ├── test_court.py
│   ├── test_booking.py
│   └── test_pricing.py
│
└── static/
    └── description/
        ├── icon.png
        └── banner.png
```

## 🔧 Configuration

### Email Settings

Configure email templates:
- Settings → Technical → Email → Templates
- Edit "Booking Confirmation" and "Booking Cancellation"
- Customize sender, subject, body

### Cron Jobs (Optional)

Auto-mark past bookings as done:
- Settings → Technical → Automation → Scheduled Actions
- Create action: `_cron_mark_past_bookings_done`
- Run daily at 00:00

## 🌐 Integration

### With External Website

Embed booking form:
```html
<iframe src="https://your-odoo.com/booking"
        width="100%" height="800px"></iframe>
```

### With React Frontend

Use JSON API endpoints:
```javascript
// Check availability
fetch('/booking/availability', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    params: {
      court_id: 1,
      start_datetime: '2025-10-15 14:00:00',
      end_datetime: '2025-10-15 16:00:00'
    }
  })
})
```

## 🐛 Troubleshooting

### Common Issues

**Module not appearing in Apps list:**
- Check module is in addons path
- Run update apps list
- Restart Odoo service

**Bookings not creating invoices:**
- Check Accounting module is installed
- Verify user has accounting permissions
- Check company has accounting configured

**Email notifications not sending:**
- Configure mail server in Settings
- Check email templates exist
- Verify partner emails are valid

## 📞 Support

**Developer**: Wolf Business Solutions GmbH
**Location**: Bonn, Germany
**Website**: https://wolf-bs.de
**Email**: info@wolf-bs.de

**Resources:**
- [Odoo Documentation](https://www.odoo.com/documentation/15.0/)
- [Odoo Community Forum](https://www.odoo.com/forum)
- [Issue Tracker](https://github.com/Awotev/Soccer-Center-Bonn/issues)

## 📄 License

LGPL-3 - See LICENSE file for details

## 🙏 Credits

Developed by **Wolf Business Solutions GmbH** for **Soccer Center Bonn**

Built with:
- Odoo Framework 15.0
- Python 3.8+
- PostgreSQL

---

**Version**: 15.0.1.0.0
**Last Updated**: 2025-11-11
**Status**: Production Ready ✅
