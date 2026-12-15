from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    edi_file_partner = fields.Boolean(default=False, copy=False)
