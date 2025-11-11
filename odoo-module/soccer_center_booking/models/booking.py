# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta


class SoccerBooking(models.Model):
    _name = 'soccer.booking'
    _description = 'Soccer Court Booking'
    _order = 'start_datetime desc, id desc'
    _inherit = ['mail.thread', 'mail.activity.mixin', 'portal.mixin']

    name = fields.Char(
        string='Booking Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )

    court_id = fields.Many2one(
        comodel_name='soccer.court',
        string='Court',
        required=True,
        tracking=True,
        domain=[('active', '=', True)],
    )

    court_type = fields.Selection(
        related='court_id.court_type',
        string='Court Type',
        store=True,
    )

    partner_id = fields.Many2one(
        comodel_name='res.partner',
        string='Customer',
        required=True,
        tracking=True,
    )

    start_datetime = fields.Datetime(
        string='Start Time',
        required=True,
        tracking=True,
    )

    end_datetime = fields.Datetime(
        string='End Time',
        required=True,
        tracking=True,
    )

    duration_hours = fields.Float(
        string='Duration (Hours)',
        compute='_compute_duration',
        store=True,
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', required=True, tracking=True)

    price = fields.Float(
        string='Total Price (€)',
        compute='_compute_price',
        store=True,
    )

    number_of_players = fields.Integer(
        string='Number of Players',
        default=12,
    )

    is_birthday_package = fields.Boolean(
        string='Birthday Package',
        default=False,
        help='Include birthday celebration services',
    )

    birthday_child_name = fields.Char(
        string='Birthday Child Name',
    )

    birthday_child_age = fields.Integer(
        string='Birthday Child Age',
    )

    special_requests = fields.Text(
        string='Special Requests',
    )

    invoice_id = fields.Many2one(
        comodel_name='account.move',
        string='Invoice',
        readonly=True,
        copy=False,
    )

    invoice_status = fields.Selection([
        ('not_invoiced', 'Not Invoiced'),
        ('invoiced', 'Invoiced'),
        ('paid', 'Paid'),
    ], string='Invoice Status', default='not_invoiced', tracking=True)

    user_id = fields.Many2one(
        comodel_name='res.users',
        string='Responsible',
        default=lambda self: self.env.user,
        tracking=True,
    )

    company_id = fields.Many2one(
        comodel_name='res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company,
    )

    notes = fields.Text(
        string='Internal Notes',
    )

    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code(
                'soccer.booking'
            ) or _('New')
        return super(SoccerBooking, self).create(vals)

    @api.depends('start_datetime', 'end_datetime')
    def _compute_duration(self):
        for booking in self:
            if booking.start_datetime and booking.end_datetime:
                duration = booking.end_datetime - booking.start_datetime
                booking.duration_hours = duration.total_seconds() / 3600.0
            else:
                booking.duration_hours = 0.0

    @api.depends('court_type', 'start_datetime', 'end_datetime')
    def _compute_price(self):
        for booking in self:
            if booking.court_type and booking.start_datetime and booking.end_datetime:
                pricing_model = self.env['soccer.pricing.rule']
                booking.price = pricing_model.get_price(
                    booking.court_type,
                    booking.start_datetime,
                    booking.end_datetime
                )
            else:
                booking.price = 0.0

    @api.constrains('start_datetime', 'end_datetime')
    def _check_datetime_order(self):
        for booking in self:
            if booking.start_datetime >= booking.end_datetime:
                raise ValidationError(
                    _('End time must be after start time!')
                )

    @api.constrains('start_datetime', 'end_datetime', 'court_id')
    def _check_availability(self):
        for booking in self:
            if booking.state != 'cancelled':
                # Check for overlapping bookings
                overlapping = self.search([
                    ('court_id', '=', booking.court_id.id),
                    ('id', '!=', booking.id),
                    ('state', '!=', 'cancelled'),
                    ('start_datetime', '<', booking.end_datetime),
                    ('end_datetime', '>', booking.start_datetime),
                ])

                if overlapping:
                    raise ValidationError(
                        _('Court is not available for the selected time slot!\n'
                          'Conflicting booking: %s') % overlapping[0].name
                    )

    @api.constrains('number_of_players', 'court_id')
    def _check_capacity(self):
        for booking in self:
            if booking.number_of_players > booking.court_id.capacity:
                raise ValidationError(
                    _('Number of players (%d) exceeds court capacity (%d)!') % (
                        booking.number_of_players,
                        booking.court_id.capacity
                    )
                )

    def action_confirm(self):
        """Confirm the booking"""
        for booking in self:
            if booking.state != 'draft':
                raise UserError(_('Only draft bookings can be confirmed!'))

            booking.write({'state': 'confirmed'})

            # Send confirmation email
            template = self.env.ref(
                'soccer_center_booking.email_template_booking_confirmation',
                raise_if_not_found=False
            )
            if template:
                template.send_mail(booking.id, force_send=True)

            # Create invoice
            booking._create_invoice()

    def action_done(self):
        """Mark booking as done"""
        for booking in self:
            if booking.state != 'confirmed':
                raise UserError(_('Only confirmed bookings can be marked as done!'))
            booking.write({'state': 'done'})

    def action_cancel(self):
        """Cancel the booking"""
        for booking in self:
            if booking.state == 'done':
                raise UserError(_('Cannot cancel a completed booking!'))

            booking.write({'state': 'cancelled'})

            # Send cancellation email
            template = self.env.ref(
                'soccer_center_booking.email_template_booking_cancellation',
                raise_if_not_found=False
            )
            if template:
                template.send_mail(booking.id, force_send=True)

    def action_reset_to_draft(self):
        """Reset booking to draft"""
        for booking in self:
            booking.write({'state': 'draft'})

    def action_view_invoice(self):
        """Action to view invoice"""
        self.ensure_one()
        if not self.invoice_id:
            raise UserError(_('No invoice found for this booking!'))

        return {
            'name': _('Invoice'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': self.invoice_id.id,
        }

    def _create_invoice(self):
        """Create invoice for the booking"""
        self.ensure_one()

        if self.invoice_id:
            return self.invoice_id

        # Get invoice product (court booking service)
        product = self.env.ref(
            'soccer_center_booking.product_court_booking',
            raise_if_not_found=False
        )

        if not product:
            # Create a simple invoice line without product
            invoice_line_vals = {
                'name': _('Court Booking: %s - %s') % (
                    self.court_id.name,
                    self.start_datetime.strftime('%Y-%m-%d %H:%M')
                ),
                'quantity': self.duration_hours,
                'price_unit': self.price / self.duration_hours if self.duration_hours else 0,
            }
        else:
            invoice_line_vals = {
                'product_id': product.id,
                'name': _('Court Booking: %s - %s') % (
                    self.court_id.name,
                    self.start_datetime.strftime('%Y-%m-%d %H:%M')
                ),
                'quantity': self.duration_hours,
                'price_unit': self.price / self.duration_hours if self.duration_hours else 0,
            }

        invoice_vals = {
            'move_type': 'out_invoice',
            'partner_id': self.partner_id.id,
            'invoice_origin': self.name,
            'invoice_line_ids': [(0, 0, invoice_line_vals)],
        }

        invoice = self.env['account.move'].create(invoice_vals)
        self.write({
            'invoice_id': invoice.id,
            'invoice_status': 'invoiced',
        })

        return invoice

    def _get_portal_return_action(self):
        """Return action for portal users"""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': '/my/bookings/%s' % self.id,
            'target': 'self',
        }

    @api.model
    def _cron_mark_past_bookings_done(self):
        """Cron job to automatically mark past bookings as done"""
        past_bookings = self.search([
            ('state', '=', 'confirmed'),
            ('end_datetime', '<', fields.Datetime.now()),
        ])
        past_bookings.action_done()

        return True
