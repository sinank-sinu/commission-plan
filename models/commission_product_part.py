# -*- coding: utf-8 -*-

from odoo import api, fields, models

class CommissionProductPart(models.Model):
    _name = 'commission.product.part'
    _description = 'Commission Product Part'

    commission_part_ids = fields.Many2one('crm.commission')
    product_id = fields.Many2one('product.template',string='product')
    list_price = fields.Monetary(string='Price')
    category_id = fields.Many2one('product.category',string='categories')
    rate_percent = fields.Monetary(string='Rate(%)')
    currency_id = fields.Many2one('res.currency',string='Currency')
    max_commission = fields.Monetary(string='Maximum Commission Amount',compute='compute_max_commission' ,store=True)

    @api.depends('rate_percent', 'list_price')
    def compute_max_commission(self):
        """this function is for computing the subtotal"""
        for line in self:
            line.max_commission = line.rate_percent * line.list_price


