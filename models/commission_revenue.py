# -*- coding: utf-8 -*-

from odoo import fields,models,api

class CommissionRevenue(models.Model):
    _name = 'commission.revenue'
    _description = 'Commission Revenue Part'
    _order = 'sequence, id'

    commission_id = fields.Many2one('crm.commission', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=10)
    from_amount = fields.Monetary(string='From Amount')
    to_amount = fields.Monetary(string='To Amount')
    rate_percent = fields.Float(string='Rate (%)')
    currency_id = fields.Many2one('res.currency',string='Currency')

