from odoo import models, fields

class ResUsers(models.Model):
    _inherit = 'res.users'

    commission_plan_ids = fields.Many2one(
        'crm.commission',
        string='Commission Plan',
        domain="[('active', '=', True)]"
    )




