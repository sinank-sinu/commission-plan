from odoo import api, fields, models


class CrmCommission(models.Model):
    _name = 'crm.commission'
    _description = 'CRM Commission'

    name = fields.Char(string='Name')
    active = fields.Boolean(default=True)
    from_date = fields.Datetime(default=fields.Datetime.now,string='From Date')
    to_date = fields.Datetime(default=fields.Datetime.now,string='To Date')
    type = fields.Selection([
        ('product_wise', 'Product Wise'),
        ('revenue_wise', 'Revenue Wise'),
    ])
    commission_part_ids = fields.One2many('commission.product.part','commission_part_ids',
        string='Commission Parts'
    )
    revenue_mode = fields.Selection([
        ('straight', 'Straight'),
        ('graduated', 'Graduated')
    ], string='Mode', default='straight')
    revenue_part_ids = fields.One2many('commission.revenue', 'commission_id',
                                       string='Revenue Ranges')
