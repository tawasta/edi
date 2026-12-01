from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    originator_partner_id = fields.Many2one(
        "res.partner", string="Originator partner", copy=False
    )
