# -*- coding: utf-8 -*-

from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta


class TestPricingRule(TransactionCase):

    def setUp(self):
        super(TestPricingRule, self).setUp()

        # Create pricing rules
        self.pricing_soccer_morning = self.env['soccer.pricing.rule'].create({
            'name': 'Soccer Morning',
            'court_type': 'soccer',
            'start_time': 10.0,
            'end_time': 14.0,
            'price_per_hour': 22.0,
        })

        self.pricing_soccer_evening = self.env['soccer.pricing.rule'].create({
            'name': 'Soccer Evening',
            'court_type': 'soccer',
            'start_time': 17.0,
            'end_time': 23.0,
            'price_per_hour': 34.0,
        })

        self.pricing_beach = self.env['soccer.pricing.rule'].create({
            'name': 'Beach All Day',
            'court_type': 'beach',
            'start_time': 10.0,
            'end_time': 23.0,
            'price_per_hour': 10.0,
        })

    def test_pricing_rule_creation(self):
        """Test pricing rule creation"""
        self.assertTrue(self.pricing_soccer_morning.exists())
        self.assertEqual(self.pricing_soccer_morning.court_type, 'soccer')
        self.assertEqual(self.pricing_soccer_morning.price_per_hour, 22.0)

    def test_time_validation(self):
        """Test time validation"""
        # End time must be after start time
        with self.assertRaises(ValidationError):
            self.env['soccer.pricing.rule'].create({
                'name': 'Invalid Rule',
                'court_type': 'soccer',
                'start_time': 20.0,
                'end_time': 10.0,  # Before start time
                'price_per_hour': 30.0,
            })

    def test_price_validation(self):
        """Test price validation"""
        # Price must be greater than 0
        with self.assertRaises(ValidationError):
            self.env['soccer.pricing.rule'].create({
                'name': 'Invalid Rule',
                'court_type': 'soccer',
                'start_time': 10.0,
                'end_time': 14.0,
                'price_per_hour': 0.0,  # Invalid price
            })

    def test_get_price_morning(self):
        """Test getting price for morning booking"""
        now = datetime.now()
        start = now.replace(hour=10, minute=0, second=0, microsecond=0)
        end = start + timedelta(hours=2)

        price = self.env['soccer.pricing.rule'].get_price('soccer', start, end)

        # 2 hours * 22€/hour = 44€
        self.assertEqual(price, 44.0)

    def test_get_price_evening(self):
        """Test getting price for evening booking"""
        now = datetime.now()
        start = now.replace(hour=18, minute=0, second=0, microsecond=0)
        end = start + timedelta(hours=2)

        price = self.env['soccer.pricing.rule'].get_price('soccer', start, end)

        # 2 hours * 34€/hour = 68€
        self.assertEqual(price, 68.0)

    def test_get_price_beach(self):
        """Test getting price for beach court"""
        now = datetime.now()
        start = now.replace(hour=15, minute=0, second=0, microsecond=0)
        end = start + timedelta(hours=3)

        price = self.env['soccer.pricing.rule'].get_price('beach', start, end)

        # 3 hours * 10€/hour = 30€
        self.assertEqual(price, 30.0)

    def test_get_hourly_rate_morning(self):
        """Test getting hourly rate for morning"""
        now = datetime.now()
        time = now.replace(hour=11, minute=0, second=0, microsecond=0)

        rate = self.env['soccer.pricing.rule'].get_hourly_rate('soccer', time)

        self.assertEqual(rate, 22.0)

    def test_get_hourly_rate_evening(self):
        """Test getting hourly rate for evening"""
        now = datetime.now()
        time = now.replace(hour=19, minute=0, second=0, microsecond=0)

        rate = self.env['soccer.pricing.rule'].get_hourly_rate('soccer', time)

        self.assertEqual(rate, 34.0)

    def test_get_hourly_rate_beach(self):
        """Test getting hourly rate for beach"""
        now = datetime.now()
        time = now.replace(hour=15, minute=0, second=0, microsecond=0)

        rate = self.env['soccer.pricing.rule'].get_hourly_rate('beach', time)

        self.assertEqual(rate, 10.0)

    def test_default_price_fallback(self):
        """Test default price fallback when no rule matches"""
        now = datetime.now()
        start = now.replace(hour=5, minute=0, second=0, microsecond=0)
        end = start + timedelta(hours=1)

        # No rule for 5:00 AM, should return default price
        price = self.env['soccer.pricing.rule'].get_price('soccer', start, end)

        # Default is 30€/hour
        self.assertEqual(price, 30.0)

    def test_price_calculation_with_half_hours(self):
        """Test price calculation with half-hour durations"""
        now = datetime.now()
        start = now.replace(hour=10, minute=0, second=0, microsecond=0)
        end = start + timedelta(hours=1, minutes=30)

        price = self.env['soccer.pricing.rule'].get_price('soccer', start, end)

        # 1.5 hours * 22€/hour = 33€
        self.assertEqual(price, 33.0)
