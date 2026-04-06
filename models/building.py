from odoo import models, fields,api
from odoo.exceptions import ValidationError

class Building(models.Model):
    _name = 'building'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'code'
    active = fields.Boolean(required=True)


    no=  fields.Char()
    code = fields.Char()
    description  = fields.Text()
    
    
    
    




