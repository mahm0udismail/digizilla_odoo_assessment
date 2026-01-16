# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date
from dateutil.relativedelta import relativedelta


class Digizilla(models.Model):
    _name = 'digizilla.digizilla'
    _description = 'Digizilla Customer'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', required=True, tracking=True)
    birth_date = fields.Date(string='Birth Date', tracking=True)
    age = fields.Float(string='Age', compute='_compute_age', store=True)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
    ], string='Gender', tracking=True)
    country_id = fields.Many2one('res.country', string='Country', tracking=True)
    customer_id = fields.Many2one('res.partner', string='Customer', required=True, tracking=True)
    no_of_sales_orders = fields.Float(string='Number of Sales Orders', compute='_compute_no_of_sales_orders', store=True)
    tag_ids = fields.Many2many('digizilla.tag', string='Tags')
    notes = fields.Html(string='Notes')
    comments = fields.Text(string='Comments')

    @api.depends('birth_date')
    def _compute_age(self):
        for record in self:
            if record.birth_date:
                today = date.today()
                delta = relativedelta(today, record.birth_date)
                record.age = delta.years + (delta.months / 12.0)
            else:
                record.age = 0.0

    @api.depends('customer_id')
    def _compute_no_of_sales_orders(self):
        for record in self:
            if record.customer_id:
                record.no_of_sales_orders = float(self.env['sale.order'].search_count([
                    ('partner_id', '=', record.customer_id.id)
                ]))
            else:
                record.no_of_sales_orders = 0.0


class DigizillaTag(models.Model):
    _name = 'digizilla.tag'
    _description = 'Digizilla Tag'

    name = fields.Char(string='Tag Name', required=True)
    color = fields.Integer(string='Color')
