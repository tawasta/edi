import logging
from pathlib import Path

from odoo import fields, models
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class AccountMove(models.Model):
    _inherit = "account.move"

    edi_file_generated = fields.Boolean(default=False, copy=False)

    def action_einvoice_send(self):
        for record in self:
            if record.partner_id.edi_file_partner:
                record.einvoice_generate_file()

        return super(
            AccountMove, self.filtered(lambda r: not r.partner_id.edi_file_partner)
        ).action_einvoice_send()

    def einvoice_generate_file(self):
        for record in self:
            if record.edi_file_generated:
                raise UserError(
                    self.env._(
                        "This invoice has already been sent as an"
                        "eInvoice with a generated file"
                    )
                )

            record.validate_einvoice()

            transmit_method = record.transmit_method_id.name
            _logger.debug(
                "Sending '%s' as '%s' with EDI file", record.name, transmit_method
            )

            ubl_file_path = (
                self.env["ir.config_parameter"]
                .sudo()
                .get_param("edi_invoice_export_ubl.path")
            )

            if ubl_file_path:
                for edi_invoice in record.edi_document_ids:
                    attach = edi_invoice.attachment_id
                    file_path = Path(f"{ubl_file_path}{attach.name}")
                    with open(file_path, "wb") as file:
                        content = attach.raw.decode("utf-8") if attach.raw else ""
                        file.write(content)

            record.write(
                {
                    "date_einvoice_sent": fields.Date.today(),
                    "is_move_sent": True,
                    "is_being_sent": False,
                    "edi_file_generated": True,
                }
            )

            _logger.debug(
                "Generated EDI file '%s' as '%s'", record.name, transmit_method
            )
