from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    originator_partner_id = fields.Many2one(
        "res.partner", related="sale_id.originator_partner_id"
    )
