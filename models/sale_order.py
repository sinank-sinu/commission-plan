# -*- coding: utf-8 -*-

from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    commission_amount = fields.Monetary(
        string="Calculated Commission",
        compute="compute_commission_amount",
        store=True
    )

    @api.depends('user_id', 'team_id', 'order_line.price_subtotal', 'order_line.product_id', 'amount_untaxed')
    def compute_commission_amount(self):
        """Calculates commission using either Product-wise or Revenue-wise tier rules."""
        for order in self:
            total_commission = 0.0

            plan = order.user_id.commission_plan_ids or order.team_id.commission_plan_id

            if plan:
                if plan.type == 'product_wise':
                    for line in order.order_line:
                        if line.product_id:
                            rule = plan.commission_part_ids.filtered(
                                lambda r: r.product_id == line.product_id.product_tmpl_id
                            )

                            if rule:
                                active_rule = rule[0]
                                line_commission = active_rule.rate_percent * line.price_subtotal
                                total_commission += line_commission

                elif plan.type == 'revenue_wise':
                    total_revenue = order.amount_untaxed

                    if plan.revenue_mode == 'straight':
                        rule = plan.revenue_part_ids.filtered(
                            lambda r: r.from_amount <= total_revenue <= r.to_amount
                        )
                        if rule:
                            active_rule = rule[0]

                            commission = active_rule.rate_percent * total_revenue
                            total_commission += commission


                    elif plan.revenue_mode == 'graduated':
                        sorted_rules = plan.revenue_part_ids.sorted(key=lambda r: r.from_amount)
                        process = 0.0
                        for rule in sorted_rules:
                            if total_revenue > process:
                                upper_limit = rule.to_amount if rule.to_amount else total_revenue
                                applicable_min = min(total_revenue, upper_limit)
                                applicable_amount = applicable_min - process
                                if applicable_amount > 0:
                                    total_commission += applicable_amount * rule.rate_percent
                                    process = upper_limit

        order.commission_amount = total_commission

    @api.onchange('team_id')
    def salesperson_domain(self):

        """ Dynamically filters Salespersons based on the selected Sales Team """
        domain = [('share', '=', False)]

        if self.team_id:
            team_member_ids = self.team_id.member_ids.ids

            domain = [('id', 'in', team_member_ids)]

            if self.user_id and self.user_id.id not in team_member_ids:
                self.user_id = False

        return {'domain': {'user_id': domain}}
