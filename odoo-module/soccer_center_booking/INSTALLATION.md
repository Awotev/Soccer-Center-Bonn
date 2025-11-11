# Soccer Center Booking - Installation Guide

Complete step-by-step installation guide for the Soccer Center Booking Odoo module.

## 📋 Prerequisites

### System Requirements

- **Operating System**: Linux (Ubuntu 20.04+ recommended), macOS, or Windows
- **Python**: 3.8 or higher
- **PostgreSQL**: 10 or higher
- **Odoo**: Version 15.0 or higher (Community or Enterprise)
- **RAM**: Minimum 2GB, Recommended 4GB+
- **Disk Space**: Minimum 500MB for module

### Required Odoo Modules

The following Odoo modules must be installed (most are installed by default):
- `base` - Base Odoo framework
- `web` - Web interface
- `website` - Website builder
- `portal` - Customer portal
- `account` - Accounting (for invoicing)
- `mail` - Email integration

## 🚀 Installation Steps

### Method 1: Standard Installation (Recommended)

#### Step 1: Copy Module to Addons Directory

```bash
# Navigate to your Odoo addons directory
cd /path/to/odoo/addons/

# Copy the module
cp -r /path/to/soccer_center_booking ./

# Set proper permissions
chmod -R 755 soccer_center_booking
chown -R odoo:odoo soccer_center_booking  # If running as odoo user
```

**Default addons paths:**
- Linux: `/opt/odoo/addons/` or `/usr/lib/python3/dist-packages/odoo/addons/`
- Docker: `/mnt/extra-addons/`
- Custom: Check your `odoo.conf` file for `addons_path`

#### Step 2: Update Odoo Configuration

Edit your `odoo.conf` file:

```ini
[options]
addons_path = /opt/odoo/addons,/opt/odoo/custom-addons
# Add your custom addons path if needed
```

#### Step 3: Restart Odoo Service

```bash
# For systemd service
sudo systemctl restart odoo

# For manual installation
./odoo-bin -c /path/to/odoo.conf

# For Docker
docker restart odoo
```

#### Step 4: Update Apps List

1. Log in to Odoo as Administrator
2. Go to **Apps** menu
3. Click **Update Apps List** (you may need to activate Developer Mode)
4. Click **Update** in the confirmation dialog

**To activate Developer Mode:**
- Settings → Activate the developer mode (at the bottom of the page)
- Or add `?debug=1` to your URL

#### Step 5: Install the Module

1. In the **Apps** menu, search for "Soccer Center Booking"
2. Click on the module card
3. Click **Install** button
4. Wait for installation to complete (30-60 seconds)
5. The module will automatically load initial data (courts, pricing rules)

### Method 2: Command Line Installation

```bash
# Install module via command line
./odoo-bin -c /path/to/odoo.conf -d your_database -i soccer_center_booking --stop-after-init

# Then restart normally
./odoo-bin -c /path/to/odoo.conf
```

### Method 3: Docker Installation

```bash
# Add volume mount for custom addons
docker run -d \
  -v /path/to/soccer_center_booking:/mnt/extra-addons/soccer_center_booking \
  -p 8069:8069 \
  --name odoo \
  odoo:15.0

# Then install via Odoo UI as described above
```

## 🔧 Post-Installation Configuration

### 1. Verify Installation

Check that the module is installed:
1. Go to **Apps** menu
2. Remove the "Apps" filter
3. Search for "Soccer Center Booking"
4. Status should show as "Installed"

### 2. Configure Email Settings

**Important**: Configure email to send booking confirmations

1. Go to **Settings → General Settings → Discuss**
2. Set **External Email Servers**
3. Add your SMTP server details:
   ```
   SMTP Server: smtp.gmail.com (or your provider)
   SMTP Port: 587
   Connection Security: TLS (STARTTLS)
   Username: your-email@example.com
   Password: your-app-password
   ```

**For Gmail:**
- Enable 2-factor authentication
- Generate an App Password
- Use the App Password in Odoo

### 3. Verify Master Data

The module automatically creates:
- **6 Courts**: Soccer 1-3, Beach 1-3
- **4 Pricing Rules**: Morning, Afternoon, Evening rates

Verify data:
1. **Courts**: Soccer Booking → Configuration → Courts
2. **Pricing**: Soccer Booking → Configuration → Pricing Rules

### 4. Create Test Booking (Optional)

1. Go to **Soccer Booking → Bookings → All Bookings**
2. Click **Create**
3. Fill in booking details
4. Click **Save**
5. Click **Confirm** to test workflow

### 5. Configure User Permissions

Create users with appropriate access:

**For Staff (Full Access):**
1. Settings → Users & Companies → Users
2. Create/edit user
3. Access Rights → Add "Soccer Booking / Manager"

**For Reception Staff (Limited Access):**
1. Add "Soccer Booking / User"
2. Can create and manage bookings

**For Customers (Portal Access):**
1. Add "Portal" access
2. Automatically gets portal booking access

## 🧪 Testing Installation

### Test 1: Backend Access

1. Navigate to: Soccer Booking menu (should appear in main menu)
2. Check submenu items:
   - Bookings → All Bookings ✓
   - Configuration → Courts ✓
   - Configuration → Pricing Rules ✓

### Test 2: Website Access

1. Visit: `http://your-odoo-domain.com/booking`
2. Should see booking page with 6 courts
3. Click "Book Now" on any court

### Test 3: Portal Access

1. Create a customer user with portal access
2. Login as that user
3. Visit: `/my/bookings`
4. Should see empty booking list or existing bookings

### Test 4: API Endpoints

Test JSON API:

```bash
# Test availability check
curl -X POST http://your-odoo-domain.com/booking/availability \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "params": {
      "court_id": 1,
      "start_datetime": "2025-12-01 14:00:00",
      "end_datetime": "2025-12-01 16:00:00"
    }
  }'
```

### Test 5: Run Unit Tests

```bash
# Run module tests
./odoo-bin -c odoo.conf -d test_db \
  -i soccer_center_booking \
  --test-enable \
  --stop-after-init \
  --log-level=test
```

All tests should pass ✅

## 🐛 Troubleshooting

### Module Not Appearing

**Problem**: Module doesn't appear in Apps list

**Solutions**:
1. Check module is in correct addons directory
2. Check `addons_path` in `odoo.conf`
3. Restart Odoo service
4. Update Apps List (Apps → Update Apps List)
5. Remove "Apps" filter in search
6. Check Odoo logs for errors: `tail -f /var/log/odoo/odoo.log`

### Installation Fails

**Problem**: Error during installation

**Solutions**:
1. Check Odoo logs for detailed error
2. Verify all dependencies are installed
3. Check database user has proper permissions
4. Try installing dependencies first (account, portal, website)
5. Check Python version (must be 3.8+)

### Missing Menu Items

**Problem**: Soccer Booking menu not visible

**Solutions**:
1. Check user has proper access rights
2. Add "Soccer Booking / User" or "Soccer Booking / Manager" group
3. Refresh browser (Ctrl+F5)
4. Clear browser cache

### Email Not Sending

**Problem**: Booking confirmation emails not sent

**Solutions**:
1. Configure outgoing mail server (Settings → Technical → Email → Outgoing Mail Servers)
2. Test email server connection
3. Check email templates exist (Settings → Technical → Email → Templates)
4. Verify partner has email address
5. Check Odoo logs for SMTP errors

### Court Data Not Loading

**Problem**: No courts visible after installation

**Solutions**:
1. Check data files loaded: Soccer Booking → Configuration → Courts
2. Reinstall module (Apps → Soccer Center Booking → Upgrade)
3. Manually load data:
   ```bash
   ./odoo-bin -c odoo.conf -d your_db \
     -i soccer_center_booking \
     --update soccer_center_booking \
     --stop-after-init
   ```

### Database Errors

**Problem**: Database constraint or permission errors

**Solutions**:
1. Check PostgreSQL is running: `sudo systemctl status postgresql`
2. Verify database user permissions:
   ```sql
   GRANT ALL PRIVILEGES ON DATABASE odoo_db TO odoo_user;
   ```
3. Check database encoding is UTF-8
4. Recreate database if necessary

## 📊 Optional: Load Demo Data

To load demo bookings for testing:

```bash
./odoo-bin -c odoo.conf -d your_db \
  -i soccer_center_booking \
  --demo soccer_center_booking \
  --stop-after-init
```

This creates:
- 3 demo customers
- 5 demo bookings in various states

## 🔄 Upgrading

To upgrade to a newer version:

```bash
# 1. Backup your database
pg_dump your_database > backup.sql

# 2. Replace module files
cp -r new_soccer_center_booking /path/to/odoo/addons/

# 3. Upgrade module
./odoo-bin -c odoo.conf -d your_db \
  -u soccer_center_booking \
  --stop-after-init

# 4. Restart Odoo
sudo systemctl restart odoo
```

## 🌐 Production Deployment

### Recommended Setup

1. **Use a reverse proxy** (Nginx/Apache)
2. **Enable HTTPS** (Let's Encrypt)
3. **Configure workers** (for better performance)
4. **Set up backups** (daily database backups)
5. **Configure logging** (proper log rotation)

### Example Nginx Configuration

```nginx
server {
    listen 80;
    server_name booking.soccer-center-bonn.de;

    location / {
        proxy_pass http://localhost:8069;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Security Checklist

- [ ] Change admin password
- [ ] Enable two-factor authentication
- [ ] Configure firewall rules
- [ ] Set up SSL/TLS certificate
- [ ] Regular database backups
- [ ] Monitor error logs
- [ ] Update Odoo regularly

## 📞 Support

If you encounter issues not covered in this guide:

1. Check Odoo logs: `/var/log/odoo/odoo.log`
2. Search Odoo Community Forum: https://www.odoo.com/forum
3. Contact developer: info@wolf-bs.de
4. Report issues: https://github.com/Awotev/Soccer-Center-Bonn/issues

## ✅ Installation Checklist

Use this checklist to track your installation:

- [ ] Prerequisites verified
- [ ] Module copied to addons directory
- [ ] Odoo configuration updated
- [ ] Odoo service restarted
- [ ] Apps list updated
- [ ] Module installed successfully
- [ ] Email settings configured
- [ ] Master data verified (6 courts, 4 pricing rules)
- [ ] User permissions configured
- [ ] Test booking created
- [ ] Website access tested
- [ ] Portal access tested
- [ ] Unit tests passed
- [ ] Production deployment configured (if applicable)

---

**Installation Time**: ~15-30 minutes
**Difficulty**: Intermediate
**Version**: 15.0.1.0.0
