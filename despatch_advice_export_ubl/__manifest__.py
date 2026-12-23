##############################################################################
#
#    Author: Futural Oy
#    Copyright 2026 Futural Oy (https://futural.fi)
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program. If not, see http://www.gnu.org/licenses/agpl.html
#
##############################################################################

{
    "name": "Despatch Advice UBL",
    "summary": "Despatch Advice UBL",
    "version": "19.0.1.0.5",
    "category": "Stock",
    "website": "https://github.com/tawasta/edi",
    "author": "Futural",
    "license": "AGPL-3",
    "application": False,
    "installable": True,
    "depends": [
        "base_ubl_generate",
        "account_tax_unece",
        "l10n_fi_edicode",
        "pdf_xml_attachment",
        "product_harmonized_system",
        "product_net_weight",
        "sale_order_consignment",
        "sale_order_line_reference",
        "sale_stock",
        "stock_picking_volume",
        "stock_picking_edi_fields",
        "stock_picking_sscc",
    ],
    "data": [
        "data/ir_cron.xml",
        "report/ir_actions_report.xml",
        "security/res_groups.xml",
        "views/stock_picking.xml",
    ],
}
