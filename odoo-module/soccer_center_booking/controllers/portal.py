# -*- coding: utf-8 -*-

from odoo import http, _
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal, pager as portal_pager
from odoo.exceptions import AccessError, MissingError


class BookingPortal(CustomerPortal):

    def _prepare_home_portal_values(self, counters):
        """Add booking count to portal home page"""
        values = super()._prepare_home_portal_values(counters)

        if 'booking_count' in counters:
            booking_count = request.env['soccer.booking'].search_count([
                ('partner_id', '=', request.env.user.partner_id.id)
            ])
            values['booking_count'] = booking_count

        return values

    @http.route(['/my/bookings', '/my/bookings/page/<int:page>'],
                type='http', auth='user', website=True)
    def portal_my_bookings(self, page=1, date_begin=None, date_end=None,
                          sortby=None, filterby=None, **kwargs):
        """
        Customer portal: My Bookings

        URL: /my/bookings
        Accessible by logged-in users to view their own bookings
        """
        values = self._prepare_portal_layout_values()

        BookingModel = request.env['soccer.booking']
        partner = request.env.user.partner_id

        # Domain filter
        domain = [('partner_id', '=', partner.id)]

        # Searchbar filters
        searchbar_filters = {
            'all': {'label': _('All'), 'domain': []},
            'draft': {'label': _('Draft'), 'domain': [('state', '=', 'draft')]},
            'confirmed': {'label': _('Confirmed'), 'domain': [('state', '=', 'confirmed')]},
            'done': {'label': _('Done'), 'domain': [('state', '=', 'done')]},
            'cancelled': {'label': _('Cancelled'), 'domain': [('state', '=', 'cancelled')]},
        }

        # Default filter
        if not filterby:
            filterby = 'all'

        domain += searchbar_filters[filterby]['domain']

        # Searchbar sorting
        searchbar_sortings = {
            'date': {'label': _('Booking Date'), 'order': 'start_datetime desc'},
            'name': {'label': _('Reference'), 'order': 'name desc'},
            'court': {'label': _('Court'), 'order': 'court_id'},
            'state': {'label': _('Status'), 'order': 'state'},
        }

        # Default sort
        if not sortby:
            sortby = 'date'

        order = searchbar_sortings[sortby]['order']

        # Count bookings
        booking_count = BookingModel.search_count(domain)

        # Pager
        pager = portal_pager(
            url='/my/bookings',
            url_args={'date_begin': date_begin, 'date_end': date_end,
                     'sortby': sortby, 'filterby': filterby},
            total=booking_count,
            page=page,
            step=self._items_per_page
        )

        # Get bookings
        bookings = BookingModel.search(
            domain,
            order=order,
            limit=self._items_per_page,
            offset=pager['offset']
        )

        # Values for template
        values.update({
            'bookings': bookings,
            'page_name': 'booking',
            'pager': pager,
            'default_url': '/my/bookings',
            'searchbar_sortings': searchbar_sortings,
            'searchbar_filters': searchbar_filters,
            'sortby': sortby,
            'filterby': filterby,
        })

        return request.render('soccer_center_booking.portal_my_bookings', values)

    @http.route(['/my/bookings/<int:booking_id>'],
                type='http', auth='user', website=True)
    def portal_my_booking_detail(self, booking_id, access_token=None, **kwargs):
        """
        Customer portal: Booking Detail

        URL: /my/bookings/123
        View details of a specific booking
        """
        try:
            booking_sudo = self._document_check_access(
                'soccer.booking', booking_id, access_token
            )
        except (AccessError, MissingError):
            return request.redirect('/my')

        # Ensure user can only access their own bookings
        if booking_sudo.partner_id != request.env.user.partner_id:
            return request.redirect('/my/bookings')

        values = {
            'booking': booking_sudo,
            'page_name': 'booking',
        }

        # Add success/error messages from URL params
        if kwargs.get('message'):
            values['message'] = kwargs.get('message')
        if kwargs.get('error'):
            values['error'] = kwargs.get('error')

        return request.render('soccer_center_booking.portal_my_booking_detail', values)

    @http.route(['/my/bookings/<int:booking_id>/pdf'],
                type='http', auth='user', website=True)
    def portal_my_booking_pdf(self, booking_id, access_token=None, **kwargs):
        """
        Download booking confirmation as PDF

        URL: /my/bookings/123/pdf
        """
        try:
            booking_sudo = self._document_check_access(
                'soccer.booking', booking_id, access_token
            )
        except (AccessError, MissingError):
            return request.redirect('/my')

        # Ensure user can only access their own bookings
        if booking_sudo.partner_id != request.env.user.partner_id:
            return request.redirect('/my/bookings')

        # Generate PDF report
        pdf, _ = request.env.ref(
            'soccer_center_booking.action_report_booking_confirmation'
        ).sudo()._render_qweb_pdf([booking_id])

        pdfhttpheaders = [
            ('Content-Type', 'application/pdf'),
            ('Content-Length', len(pdf)),
            ('Content-Disposition', 'attachment; filename="Booking-%s.pdf"' % booking_sudo.name),
        ]

        return request.make_response(pdf, headers=pdfhttpheaders)

    def _document_check_access(self, model_name, document_id, access_token=None):
        """Check if user has access to document"""
        document = request.env[model_name].browse([document_id])
        document_sudo = document.sudo()

        try:
            document.check_access_rights('read')
            document.check_access_rule('read')
        except AccessError:
            if access_token:
                # Try to access with access token
                document_sudo = document_sudo.sudo()
            else:
                raise

        return document_sudo
