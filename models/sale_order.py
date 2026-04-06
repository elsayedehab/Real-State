from odoo import models, fields,api
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    property_id=fields.Many2one('property')
#python inheritance
    def action_confirm(self):
        res=super(SaleOrder,self).action_confirm()
        print("Inside action_confirm method")
        return res





