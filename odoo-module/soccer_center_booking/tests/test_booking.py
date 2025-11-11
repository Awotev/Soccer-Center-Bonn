# -*- coding: utf-8 -*-

from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError, UserError
from datetime import datetime, timedelta


class TestSoccerBooking(TransactionCase):

    def setUp(self):
        super(TestSoccerBooking, self).setUp()

        # Create test court
        self.court = self.env['soccer.court'].create({
            'name': 'Test Court',
            'code': 'TEST-COURT-1',
            'court_type': 'soccer',
            'capacity': 14,
            'opening_time': 10.0,
            'closing_time': 23.0,
        })

        # Create test partner
        self.partner = self.env['res.partner'].create({
            'name': 'Test Customer',
            'email': 'test@example.com',
        })

        # Time slots
        self.now = datetime.now()
        self.start_time = self.now.replace(hour=14, minute=0, second=0, microsecond=0) + timedelta(days=1)
        self.end_time = self.start_time + timedelta(hours=2)

    def test_booking_creation(self):
        """Test booking creation"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
        })

        self.assertTrue(booking.exists())
        self.assertEqual(booking.state, 'draft')
        self.assertEqual(booking.duration_hours, 2.0)
        self.assertGreater(booking.price, 0)

    def test_booking_reference_sequence(self):
        """Test booking reference number generation"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
        })

        self.assertNotEqual(booking.name, 'New')
        self.assertTrue(booking.name.startswith('BOOK-'))

    def test_duration_computation(self):
        """Test duration computation"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.start_time + timedelta(hours=3),
        })

        self.assertEqual(booking.duration_hours, 3.0)

    def test_datetime_order_validation(self):
        """Test that end time must be after start time"""
        with self.assertRaises(ValidationError):
            self.env['soccer.booking'].create({
                'partner_id': self.partner.id,
                'court_id': self.court.id,
                'start_datetime': self.end_time,
                'end_datetime': self.start_time,  # Before start time
            })

    def test_double_booking_prevention(self):
        """Test that double bookings are prevented"""
        # Create first booking
        self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
            'state': 'confirmed',
        })

        # Try to create overlapping booking
        with self.assertRaises(ValidationError):
            self.env['soccer.booking'].create({
                'partner_id': self.partner.id,
                'court_id': self.court.id,
                'start_datetime': self.start_time + timedelta(hours=1),
                'end_datetime': self.end_time + timedelta(hours=1),
                'state': 'confirmed',
            })

    def test_capacity_validation(self):
        """Test capacity validation"""
        with self.assertRaises(ValidationError):
            self.env['soccer.booking'].create({
                'partner_id': self.partner.id,
                'court_id': self.court.id,
                'start_datetime': self.start_time,
                'end_datetime': self.end_time,
                'number_of_players': 20,  # Exceeds capacity
            })

    def test_booking_confirmation(self):
        """Test booking confirmation"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
        })

        self.assertEqual(booking.state, 'draft')

        # Confirm booking
        booking.action_confirm()

        self.assertEqual(booking.state, 'confirmed')

    def test_booking_cancellation(self):
        """Test booking cancellation"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
        })

        booking.action_confirm()
        self.assertEqual(booking.state, 'confirmed')

        # Cancel booking
        booking.action_cancel()
        self.assertEqual(booking.state, 'cancelled')

    def test_booking_done(self):
        """Test marking booking as done"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
        })

        booking.action_confirm()

        # Mark as done
        booking.action_done()
        self.assertEqual(booking.state, 'done')

    def test_cannot_cancel_done_booking(self):
        """Test that completed bookings cannot be cancelled"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
        })

        booking.action_confirm()
        booking.action_done()

        # Try to cancel completed booking
        with self.assertRaises(UserError):
            booking.action_cancel()

    def test_birthday_package(self):
        """Test birthday package booking"""
        booking = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
            'is_birthday_package': True,
            'birthday_child_name': 'Test Child',
            'birthday_child_age': 10,
        })

        self.assertTrue(booking.is_birthday_package)
        self.assertEqual(booking.birthday_child_name, 'Test Child')
        self.assertEqual(booking.birthday_child_age, 10)

    def test_cancelled_booking_does_not_block_slot(self):
        """Test that cancelled bookings don't prevent new bookings"""
        # Create and cancel a booking
        booking1 = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
            'state': 'confirmed',
        })
        booking1.action_cancel()

        # Should be able to create new booking for same time slot
        booking2 = self.env['soccer.booking'].create({
            'partner_id': self.partner.id,
            'court_id': self.court.id,
            'start_datetime': self.start_time,
            'end_datetime': self.end_time,
            'state': 'confirmed',
        })

        self.assertTrue(booking2.exists())
        self.assertEqual(booking2.state, 'confirmed')
