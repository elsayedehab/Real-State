from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging
import requests

_logger = logging.getLogger(__name__)

class Property(models.Model):
    _name = 'property'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Property Record'
    active = fields.Boolean(default=True)

    name = fields.Char(required=True, default='New', size=50,translate=False)
    ref = fields.Char(default='New', readonly=True)
    description = fields.Text(tracking=1)
    postcode = fields.Char(required=True)
    date_availability = fields.Date(tracking=1)
    expected_selling_date= fields.Date(tracking=1)
    is_late = fields.Boolean()
    expected_price = fields.Float()
    selling_price = fields.Float()
    # تصحيح الـ store هنا
    diff = fields.Float(compute='_compute_diff', store=True) 
    
    bedroom = fields.Integer()
    living_room = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('east', 'East'),
        ('south', 'South'),
        ('west', 'West')
    ], default='north')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed', 'Closed')
    ], default='draft')

    owner_id = fields.Many2one('owner')
    tag_ids = fields.Many2many('tag')
    owner_address = fields.Char(related="owner_id.address", readonly=False)
    owner_phone = fields.Char(related="owner_id.phone", readonly=False)
    line_ids = fields.One2many('property.line', 'property_id')

    _sql_constraints = [
        ('unique_name', 'unique(name)', 'This name already exists')
    ]

    @api.constrains('bedroom')
    def _check_bedroom_greater_zero(self):
        for record in self: 
            if record.bedroom <= 0:
                raise ValidationError('Bedroom must be greater than 0')

    # أزرار الأكشن
    def action_draft(self):
        for record in self:
            record.create_history_record(record.state, 'draft', reason="Back to Draft")
            record.state = 'draft'

    def action_pending(self):
        for record in self:
            record.create_history_record(record.state, 'pending', reason="Moving to Pending")
            record.state = 'pending'

    def action_sold(self):
        for record in self:
            record.create_history_record(record.state, 'sold', reason="Property Sold")
            record.state = 'sold'

    def action_closed(self):
        for record in self:
            record.create_history_record(record.state, 'closed', reason="Closing Property")
            record.state = 'closed'

    def check_expected_selling_date(self):

        property_ids=self.search([])
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date < fields.Date.today():
                rec.is_late= True


    def action(self):
        print(self.env['property'].search([('name','=','property1')]))    


# odoo can not open this window himself so i made it to give him  the action
    def action_open_change_state_wizard(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.change_state_wizard_action')
        action['context']={'default_property_id':self.id}
        return action     

    @api.depends('expected_price', 'selling_price')
    def _compute_diff(self):
        for record in self:
            record.diff = record.expected_price - record.selling_price

    @api.onchange('expected_price', 'selling_price')
    def _onchange_expected_price(self):
        # الـ onchange لا يحتاج loop في العادة
        if self.expected_price < 0 or self.selling_price < 0:
            return {
                'warning': {
                    'title': 'Warning',
                    'message': 'Negative value entered!',
                    'type': 'notification'
                }
            }




    @api.model
    def create(self, vals):
        res = super(Property,self).create(vals)
        if res.ref =='New':
            res.ref=self.env['ir.sequence'].next_by_code('property_seq')
        return res




    def create_history_record(self,old_state,new_state,reason=""):
        for rec in self:
                rec.env['property.history'].create({
                    'user_id':rec.env.uid,
                    'property_id':rec.id,
                    'old_state':old_state,
                    'new_state':new_state,
                    'reason' :reason or "",
                })

    def action_open_related_owner(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.owner_action')
        view_id=self.env.ref('app_one.owner_view_form').id  
        action['res_id']=self.owner_id.id     
        action['views']=[[view_id,'form']]   
        return action 

    def get_properties(self):
        payload=dict()
        try:
            response=requests.get('http://localhost:8069/v1/properties',data=payload)
            if response.status_code==200:
                print("successfull")
            else:
                print("Fail")

        except Exception as error:
            raise ValidationError(str(error))    
        print(response.content)



class Propertyline(models.Model):
    _name = "property.line"
    _description = "Property Line" # يفضل إضافة وصف دائماً

    property_id = fields.Many2one('property')
    area = fields.Float()
    description = fields.Char()