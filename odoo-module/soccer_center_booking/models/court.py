# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class SoccerCourt(models.Model):
    _name = 'soccer.court'
    _description = 'Soccer Court'
    _order = 'sequence, name'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='Court Name',
        required=True,
        tracking=True,
    )
    code = fields.Char(
        string='Court Code',
        required=True,
        help='Unique identifier for the court (e.g., SOCCER-1, BEACH-1)',
    )
    court_type = fields.Selection([
        ('soccer', 'Soccer Court'),
        ('beach', 'Beach Court'),
    ], string='Court Type', required=True, default='soccer', tracking=True)

    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Used to order courts in lists',
    )

    active = fields.Boolean(
        string='Active',
        default=True,
        tracking=True,
    )

    capacity = fields.Integer(
        string='Max Capacity',
        default=14,
        help='Maximum number of players allowed',
    )

    opening_time = fields.Float(
        string='Opening Time',
        default=10.0,
        help='Operating hours start (24h format, e.g., 10.0 = 10:00)',
    )

    closing_time = fields.Float(
        string='Closing Time',
        default=23.0,
        help='Operating hours end (24h format, e.g., 23.0 = 23:00)',
    )

    description = fields.Text(
        string='Description',
    )

    booking_ids = fields.One2many(
        comodel_name='soccer.booking',
        inverse_name='court_id',
        string='Bookings',
    )

    booking_count = fields.Integer(
        string='Booking Count',
        compute='_compute_booking_count',
    )

    image = fields.Binary(
        string='Court Image',
        attachment=True,
    )

    _sql_constraints = [
        ('code_unique', 'UNIQUE(code)', 'Court code must be unique!'),
    ]

    @api.depends('booking_ids')
    def _compute_booking_count(self):
        for court in self:
            court.booking_count = len(court.booking_ids)

    @api.constrains('opening_time', 'closing_time')
    def _check_operating_hours(self):
        for court in self:
            if court.opening_time >= court.closing_time:
                raise ValidationError(
                    _('Closing time must be after opening time!')
                )
            if court.opening_time < 0 or court.opening_time > 24:
                raise ValidationError(
                    _('Opening time must be between 0 and 24!')
                )
            if court.closing_time < 0 or court.closing_time > 24:
                raise ValidationError(
                    _('Closing time must be between 0 and 24!')
                )

    @api.constrains('capacity')
    def _check_capacity(self):
        for court in self:
            if court.capacity <= 0:
                raise ValidationError(
                    _('Capacity must be greater than 0!')
                )

    def action_view_bookings(self):
        """Action to view all bookings for this court"""
        self.ensure_one()
        return {
            'name': _('Bookings'),
            'type': 'ir.actions.act_window',
            'res_model': 'soccer.booking',
            'view_mode': 'tree,form,calendar',
            'domain': [('court_id', '=', self.id)],
            'context': {'default_court_id': self.id},
        }

    def check_availability(self, start_datetime, end_datetime):
        """Check if court is available for given time slot"""
        self.ensure_one()

        # Check if time is within operating hours
        start_hour = start_datetime.hour + start_datetime.minute / 60.0
        end_hour = end_datetime.hour + end_datetime.minute / 60.0

        if start_hour < self.opening_time or end_hour > self.closing_time:
            return False

        # Check for overlapping bookings
        overlapping = self.env['soccer.booking'].search([
            ('court_id', '=', self.id),
            ('state', '!=', 'cancelled'),
            ('start_datetime', '<', end_datetime),
            ('end_datetime', '>', start_datetime),
        ])

        return len(overlapping) == 0

    @api.model
    def get_available_courts(self, start_datetime, end_datetime, court_type=None):
        """Get all courts available for given time slot"""
        domain = [('active', '=', True)]
        if court_type:
            domain.append(('court_type', '=', court_type))

        courts = self.search(domain)
        available_courts = courts.filtered(
            lambda c: c.check_availability(start_datetime, end_datetime)
        )

        return available_courts
