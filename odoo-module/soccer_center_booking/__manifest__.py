# -*- coding: utf-8 -*-
{
    'name': 'Soccer Center Booking',
    'version': '15.0.1.0.0',
    'category': 'Services/Booking',
    'summary': 'Booking system for Soccer Center Bonn with 6 courts and dynamic pricing',
    'description': """
Soccer Center Booking System
=============================

Professional booking system for Soccer Center Bonn.

Features:
---------
* 6 Courts: Soccer 1-3, Beach 1-3
* Online booking with real-time availability
* Dynamic pricing rules (time-based)
* Automatic invoice generation
* Email notifications (confirmation & cancellation)
* Customer portal (/my/bookings)
* Birthday packages support
* Calendar integration
* JSON API endpoints

Courts & Pricing:
-----------------
Soccer Courts (1-3):
* Morning (10:00-14:00): 22€/hour
* Afternoon (14:00-17:00): 30€/hour
* Evening (17:00-23:00): 34€/hour

Beach Courts (1-3):
* All day (10:00-23:00): 10€/hour

Developer: Wolf Business Solutions GmbH
Location: Bonn, Germany
Website: https://wolf-bs.de
    """,
    'author': 'Wolf Business Solutions GmbH',
    'website': 'https://wolf-bs.de',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'web',
        'website',
        'portal',
        'account',
        'mail',
    ],
    'data': [
        # Security
        'security/security.xml',
        'security/ir.model.access.csv',

        # Master Data
        'data/court_data.xml',
        'data/pricing_rule_data.xml',
        'data/email_template_data.xml',

        # Views
        'views/court_views.xml',
        'views/booking_views.xml',
        'views/pricing_rule_views.xml',
        'views/menu_views.xml',

        # Website Templates
        'views/website_booking_templates.xml',
        'views/portal_booking_templates.xml',
    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'soccer_center_booking/static/src/css/backend.css',
        ],
        'web.assets_frontend': [
            'soccer_center_booking/static/src/css/frontend.css',
            'soccer_center_booking/static/src/js/booking_calendar.js',
        ],
    },
    'images': [
        'static/description/banner.png',
        'static/description/icon.png',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
