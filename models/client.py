from odoo import models, fields,api
from odoo.exceptions import ValidationError
#model inheritance classical
class Client(models.Model):
    _name = 'client'
    _inherit = 'owner'






