from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'
    #model inherit type1
    property_id=fields.Many2one('property')
# python inheritance
    def action_confirm (self):
        res = super(SaleOrder, self).action_confirm()
        # res =super().action_confirm(self) another way
        print("inside action_confirm method")
        # logic
        return res


