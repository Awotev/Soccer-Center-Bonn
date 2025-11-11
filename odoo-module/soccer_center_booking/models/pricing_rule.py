# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class PricingRule(models.Model):
    _name = 'soccer.pricing.rule'
    _description = 'Pricing Rule for Court Bookings'
    _order = 'court_type, start_time'

    name = fields.Char(
        string='Rule Name',
        required=True,
        help='E.g., "Soccer Morning Rate", "Beach All-Day Rate"',
    )

    active = fields.Boolean(
        string='Active',
        default=True,
    )

    court_type = fields.Selection([
        ('soccer', 'Soccer Court'),
        ('beach', 'Beach Court'),
    ], string='Court Type', required=True)

    start_time = fields.Float(
        string='Start Time',
        required=True,
        help='Time when this rate starts (24h format, e.g., 10.0 = 10:00)',
    )

    end_time = fields.Float(
        string='End Time',
        required=True,
        help='Time when this rate ends (24h format, e.g., 14.0 = 14:00)',
    )

    price_per_hour = fields.Float(
        string='Price per Hour (€)',
        required=True,
        help='Price in euros per hour',
    )

    sequence = fields.Integer(
        string='Sequence',
        default=10,
    )

    description = fields.Text(
        string='Description',
    )

    @api.constrains('start_time', 'end_time')
    def _check_times(self):
        for rule in self:
            if rule.start_time >= rule.end_time:
                raise ValidationError(
                    _('End time must be after start time!')
                )
            if rule.start_time < 0 or rule.start_time > 24:
                raise ValidationError(
                    _('Start time must be between 0 and 24!')
                )
            if rule.end_time < 0 or rule.end_time > 24:
                raise ValidationError(
                    _('End time must be between 0 and 24!')
                )

    @api.constrains('price_per_hour')
    def _check_price(self):
        for rule in self:
            if rule.price_per_hour <= 0:
                raise ValidationError(
                    _('Price must be greater than 0!')
                )

    @api.model
    def get_price(self, court_type, start_datetime, end_datetime):
        """
        Calculate total price for a booking based on pricing rules

        Args:
            court_type: 'soccer' or 'beach'
            start_datetime: datetime object
            end_datetime: datetime object

        Returns:
            float: Total price in euros
        """
        # Calculate duration in hours
        duration_hours = (end_datetime - start_datetime).total_seconds() / 3600.0

        # Get applicable pricing rule
        start_hour = start_datetime.hour + start_datetime.minute / 60.0

        rule = self.search([
            ('court_type', '=', court_type),
            ('active', '=', True),
            ('start_time', '<=', start_hour),
            ('end_time', '>', start_hour),
        ], limit=1)

        if not rule:
            # Default fallback prices
            default_prices = {
                'soccer': 30.0,
                'beach': 10.0,
            }
            price_per_hour = default_prices.get(court_type, 30.0)
        else:
            price_per_hour = rule.price_per_hour

        total_price = duration_hours * price_per_hour

        return round(total_price, 2)

    @api.model
    def get_hourly_rate(self, court_type, datetime_obj):
        """
        Get hourly rate for a specific court type and time

        Args:
            court_type: 'soccer' or 'beach'
            datetime_obj: datetime object

        Returns:
            float: Hourly rate in euros
        """
        hour = datetime_obj.hour + datetime_obj.minute / 60.0

        rule = self.search([
            ('court_type', '=', court_type),
            ('active', '=', True),
            ('start_time', '<=', hour),
            ('end_time', '>', hour),
        ], limit=1)

        if not rule:
            default_prices = {
                'soccer': 30.0,
                'beach': 10.0,
            }
            return default_prices.get(court_type, 30.0)

        return rule.price_per_hour
