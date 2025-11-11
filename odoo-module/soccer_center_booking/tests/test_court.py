# -*- coding: utf-8 -*-

from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta


class TestSoccerCourt(TransactionCase):

    def setUp(self):
        super(TestSoccerCourt, self).setUp()

        # Create test courts
        self.court_soccer = self.env['soccer.court'].create({
            'name': 'Test Soccer Court',
            'code': 'TEST-SOCCER-1',
            'court_type': 'soccer',
            'capacity': 14,
            'opening_time': 10.0,
            'closing_time': 23.0,
        })

        self.court_beach = self.env['soccer.court'].create({
            'name': 'Test Beach Court',
            'code': 'TEST-BEACH-1',
            'court_type': 'beach',
            'capacity': 12,
            'opening_time': 10.0,
            'closing_time': 23.0,
        })

    def test_court_creation(self):
        """Test court creation"""
        self.assertTrue(self.court_soccer.exists())
        self.assertEqual(self.court_soccer.court_type, 'soccer')
        self.assertEqual(self.court_soccer.capacity, 14)

    def test_court_unique_code(self):
        """Test that court code must be unique"""
        with self.assertRaises(Exception):
            self.env['soccer.court'].create({
                'name': 'Duplicate Court',
                'code': 'TEST-SOCCER-1',  # Duplicate code
                'court_type': 'soccer',
            })

    def test_court_operating_hours_validation(self):
        """Test operating hours validation"""
        # Closing time must be after opening time
        with self.assertRaises(ValidationError):
            self.env['soccer.court'].create({
                'name': 'Invalid Court',
                'code': 'INVALID-1',
                'court_type': 'soccer',
                'opening_time': 20.0,
                'closing_time': 10.0,  # Before opening time
            })

    def test_court_capacity_validation(self):
        """Test capacity validation"""
        # Capacity must be greater than 0
        with self.assertRaises(ValidationError):
            self.env['soccer.court'].create({
                'name': 'Invalid Court',
                'code': 'INVALID-2',
                'court_type': 'soccer',
                'capacity': 0,  # Invalid capacity
            })

    def test_check_availability(self):
        """Test court availability checking"""
        now = datetime.now()
        start_time = now.replace(hour=14, minute=0, second=0, microsecond=0) + timedelta(days=1)
        end_time = start_time + timedelta(hours=2)

        # Court should be available (no bookings yet)
        available = self.court_soccer.check_availability(start_time, end_time)
        self.assertTrue(available)

        # Create a booking
        self.env['soccer.booking'].create({
            'partner_id': self.env.user.partner_id.id,
            'court_id': self.court_soccer.id,
            'start_datetime': start_time,
            'end_datetime': end_time,
            'state': 'confirmed',
        })

        # Court should not be available anymore
        available = self.court_soccer.check_availability(start_time, end_time)
        self.assertFalse(available)

    def test_get_available_courts(self):
        """Test getting available courts"""
        now = datetime.now()
        start_time = now.replace(hour=15, minute=0, second=0, microsecond=0) + timedelta(days=1)
        end_time = start_time + timedelta(hours=2)

        # All courts should be available
        available_courts = self.env['soccer.court'].get_available_courts(
            start_time, end_time
        )
        self.assertIn(self.court_soccer, available_courts)
        self.assertIn(self.court_beach, available_courts)

        # Book soccer court
        self.env['soccer.booking'].create({
            'partner_id': self.env.user.partner_id.id,
            'court_id': self.court_soccer.id,
            'start_datetime': start_time,
            'end_datetime': end_time,
            'state': 'confirmed',
        })

        # Only beach court should be available
        available_courts = self.env['soccer.court'].get_available_courts(
            start_time, end_time
        )
        self.assertNotIn(self.court_soccer, available_courts)
        self.assertIn(self.court_beach, available_courts)

    def test_booking_count_computation(self):
        """Test booking count computation"""
        self.assertEqual(self.court_soccer.booking_count, 0)

        # Create a booking
        now = datetime.now()
        start_time = now.replace(hour=16, minute=0, second=0, microsecond=0) + timedelta(days=1)
        end_time = start_time + timedelta(hours=2)

        self.env['soccer.booking'].create({
            'partner_id': self.env.user.partner_id.id,
            'court_id': self.court_soccer.id,
            'start_datetime': start_time,
            'end_datetime': end_time,
        })

        self.assertEqual(self.court_soccer.booking_count, 1)
