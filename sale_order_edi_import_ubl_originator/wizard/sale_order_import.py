from odoo import models


class SaleOrderImport(models.TransientModel):
    _inherit = "sale.order.import"

    def _prepare_order(self, parsed_order, price_source):
        res = super()._prepare_order(
            parsed_order=parsed_order, price_source=price_source
        )
        res["originator_partner_id"] = parsed_order.get("originator_id")
        return res

    def parse_ubl_sale_order(self, xml_root):
        res = super().parse_ubl_sale_order(xml_root)
        ns = xml_root.nsmap
        main_xmlns = ns.pop(None)
        ns["main"] = main_xmlns
        if "RequestForQuotation" in main_xmlns:
            root_name = "main:RequestForQuotation"
        elif "Order" in main_xmlns:
            root_name = "main:Order"
        originator_partner_xpath = xml_root.xpath(
            f"/{root_name}/cac:OriginatorCustomerParty", namespaces=ns
        )
        bdio = self.env["business.document.import"]
        if originator_partner_xpath:
            originator_dict = self.base_ubl.ubl_parse_customer_party(
                originator_partner_xpath[0], ns
            )
            if "contact" in originator_dict.keys():
                originator_dict.pop("contact")
            if "id_number" in originator_dict.keys():
                originator_dict.pop("id_number")
            if "street_number" in originator_dict.keys():
                originator_dict.pop("street_number")
            if "state_code" in originator_dict.keys():
                originator_dict.pop("state_code")
            originator_id = bdio._match_partner(
                partner_dict=originator_dict,
                chatter_msg=[],
                partner_type="",
                domain=None,
                raise_exception=False,
            )
            if not originator_id:
                originator_id = self.env["res.partner"].create(originator_dict)

            res["originator_id"] = originator_id.id
        return res
