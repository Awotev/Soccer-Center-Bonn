# -*- coding: utf-8 -*-

from odoo import http, _
from odoo.http import request
from datetime import datetime, timedelta
import json


class BookingController(http.Controller):

    @http.route('/booking', type='http', auth='public', website=True)
    def booking_page(self, **kwargs):
        """Main booking page"""
        courts = request.env['soccer.court'].sudo().search([
            ('active', '=', True)
        ], order='sequence, name')

        values = {
            'courts': courts,
            'page_name': 'booking',
        }

        return request.render('soccer_center_booking.booking_page', values)

    @http.route('/booking/calendar', type='http', auth='public', website=True)
    def booking_calendar(self, **kwargs):
        """Booking calendar view"""
        courts = request.env['soccer.court'].sudo().search([
            ('active', '=', True)
        ], order='sequence, name')

        values = {
            'courts': courts,
            'page_name': 'booking_calendar',
        }

        return request.render('soccer_center_booking.booking_calendar_page', values)

    @http.route('/booking/availability', type='json', auth='public', methods=['POST'])
    def check_availability(self, court_id=None, start_datetime=None, end_datetime=None, **kwargs):
        """
        JSON API: Check court availability

        POST /booking/availability
        {
            "court_id": 1,
            "start_datetime": "2025-10-15 14:00:00",
            "end_datetime": "2025-10-15 16:00:00"
        }

        Returns:
        {
            "available": true/false,
            "message": "Court is available"
        }
        """
        try:
            if not all([court_id, start_datetime, end_datetime]):
                return {
                    'error': True,
                    'message': _('Missing required parameters: court_id, start_datetime, end_datetime')
                }

            court = request.env['soccer.court'].sudo().browse(int(court_id))
            if not court.exists():
                return {
                    'error': True,
                    'message': _('Court not found')
                }

            # Parse datetime strings
            start_dt = datetime.strptime(start_datetime, '%Y-%m-%d %H:%M:%S')
            end_dt = datetime.strptime(end_datetime, '%Y-%m-%d %H:%M:%S')

            # Check availability
            available = court.check_availability(start_dt, end_dt)

            return {
                'error': False,
                'available': available,
                'message': _('Court is available') if available else _('Court is not available'),
                'court_name': court.name,
            }

        except Exception as e:
            return {
                'error': True,
                'message': str(e)
            }

    @http.route('/booking/pricing', type='json', auth='public', methods=['POST'])
    def get_pricing(self, court_type=None, start_datetime=None, end_datetime=None, **kwargs):
        """
        JSON API: Get pricing for a booking

        POST /booking/pricing
        {
            "court_type": "soccer",
            "start_datetime": "2025-10-15 14:00:00",
            "end_datetime": "2025-10-15 16:00:00"
        }

        Returns:
        {
            "price": 60.0,
            "duration_hours": 2.0,
            "price_per_hour": 30.0
        }
        """
        try:
            if not all([court_type, start_datetime, end_datetime]):
                return {
                    'error': True,
                    'message': _('Missing required parameters: court_type, start_datetime, end_datetime')
                }

            # Parse datetime strings
            start_dt = datetime.strptime(start_datetime, '%Y-%m-%d %H:%M:%S')
            end_dt = datetime.strptime(end_datetime, '%Y-%m-%d %H:%M:%S')

            # Calculate duration
            duration_hours = (end_dt - start_dt).total_seconds() / 3600.0

            # Get price
            pricing_model = request.env['soccer.pricing.rule'].sudo()
            total_price = pricing_model.get_price(court_type, start_dt, end_dt)
            hourly_rate = pricing_model.get_hourly_rate(court_type, start_dt)

            return {
                'error': False,
                'price': total_price,
                'duration_hours': duration_hours,
                'price_per_hour': hourly_rate,
                'currency': '€',
            }

        except Exception as e:
            return {
                'error': True,
                'message': str(e)
            }

    @http.route('/booking/create', type='json', auth='user', methods=['POST'])
    def create_booking(self, court_id=None, start_datetime=None, end_datetime=None,
                      number_of_players=12, is_birthday_package=False,
                      birthday_child_name=None, birthday_child_age=None,
                      special_requests=None, **kwargs):
        """
        JSON API: Create a new booking (requires login)

        POST /booking/create
        {
            "court_id": 1,
            "start_datetime": "2025-10-15 14:00:00",
            "end_datetime": "2025-10-15 16:00:00",
            "number_of_players": 12,
            "is_birthday_package": false,
            "special_requests": "Please prepare the grill"
        }

        Returns:
        {
            "success": true,
            "booking_id": 42,
            "booking_ref": "BOOK-0042",
            "message": "Booking created successfully"
        }
        """
        try:
            if not all([court_id, start_datetime, end_datetime]):
                return {
                    'error': True,
                    'message': _('Missing required parameters: court_id, start_datetime, end_datetime')
                }

            # Parse datetime strings
            start_dt = datetime.strptime(start_datetime, '%Y-%m-%d %H:%M:%S')
            end_dt = datetime.strptime(end_datetime, '%Y-%m-%d %H:%M:%S')

            # Get current user's partner
            partner = request.env.user.partner_id

            # Prepare booking values
            booking_vals = {
                'court_id': int(court_id),
                'partner_id': partner.id,
                'start_datetime': start_dt,
                'end_datetime': end_dt,
                'number_of_players': int(number_of_players),
                'is_birthday_package': bool(is_birthday_package),
                'special_requests': special_requests,
            }

            if is_birthday_package and birthday_child_name:
                booking_vals.update({
                    'birthday_child_name': birthday_child_name,
                    'birthday_child_age': int(birthday_child_age) if birthday_child_age else None,
                })

            # Create booking
            booking = request.env['soccer.booking'].create(booking_vals)

            # Auto-confirm if setting is enabled
            booking.action_confirm()

            return {
                'error': False,
                'success': True,
                'booking_id': booking.id,
                'booking_ref': booking.name,
                'price': booking.price,
                'message': _('Booking created successfully! Reference: %s') % booking.name,
            }

        except Exception as e:
            return {
                'error': True,
                'message': str(e)
            }

    @http.route('/booking/courts/available', type='json', auth='public', methods=['POST'])
    def get_available_courts(self, start_datetime=None, end_datetime=None,
                            court_type=None, **kwargs):
        """
        JSON API: Get all available courts for a time slot

        POST /booking/courts/available
        {
            "start_datetime": "2025-10-15 14:00:00",
            "end_datetime": "2025-10-15 16:00:00",
            "court_type": "soccer"  # optional
        }

        Returns:
        {
            "courts": [
                {"id": 1, "name": "Soccer Court 1", "type": "soccer"},
                {"id": 2, "name": "Soccer Court 2", "type": "soccer"}
            ]
        }
        """
        try:
            if not all([start_datetime, end_datetime]):
                return {
                    'error': True,
                    'message': _('Missing required parameters: start_datetime, end_datetime')
                }

            # Parse datetime strings
            start_dt = datetime.strptime(start_datetime, '%Y-%m-%d %H:%M:%S')
            end_dt = datetime.strptime(end_datetime, '%Y-%m-%d %H:%M:%S')

            # Get available courts
            court_model = request.env['soccer.court'].sudo()
            available_courts = court_model.get_available_courts(
                start_dt, end_dt, court_type
            )

            courts_data = []
            for court in available_courts:
                courts_data.append({
                    'id': court.id,
                    'name': court.name,
                    'code': court.code,
                    'type': court.court_type,
                    'capacity': court.capacity,
                })

            return {
                'error': False,
                'courts': courts_data,
                'count': len(courts_data),
            }

        except Exception as e:
            return {
                'error': True,
                'message': str(e)
            }

    @http.route('/booking/<int:booking_id>/confirm', type='http', auth='user', website=True)
    def confirm_booking(self, booking_id, **kwargs):
        """Confirm a booking (website action)"""
        booking = request.env['soccer.booking'].browse(booking_id)

        if not booking.exists():
            return request.not_found()

        # Check if user has permission
        if booking.partner_id != request.env.user.partner_id:
            return request.redirect('/my/bookings')

        try:
            booking.action_confirm()
            return request.redirect('/my/bookings?message=confirmed')
        except Exception as e:
            return request.redirect('/my/bookings?error=%s' % str(e))

    @http.route('/booking/<int:booking_id>/cancel', type='http', auth='user', website=True)
    def cancel_booking(self, booking_id, **kwargs):
        """Cancel a booking (website action)"""
        booking = request.env['soccer.booking'].browse(booking_id)

        if not booking.exists():
            return request.not_found()

        # Check if user has permission
        if booking.partner_id != request.env.user.partner_id:
            return request.redirect('/my/bookings')

        try:
            booking.action_cancel()
            return request.redirect('/my/bookings?message=cancelled')
        except Exception as e:
            return request.redirect('/my/bookings?error=%s' % str(e))
