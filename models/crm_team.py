
from odoo import fields,models
class CrmTeam(models.Model):
    _inherit = 'crm.team'

    commission_plan_id = fields.Many2one(
        'crm.commission',
        string='Commission Plan',
        domain="[('active', '=', True)]"
    )