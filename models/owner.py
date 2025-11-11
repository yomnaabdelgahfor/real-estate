from odoo import models, fields


class Owner(models.Model):
    _name = 'owner'
    _sql_constraints = [
        # (name of constrain,validition,message if vaildation not run in that)
        ('unique_name', 'unique("name")', 'This name is exist')
    ]
    property_ids= fields.One2many('property','owner_id')

    name = fields.Char(required=1,default='New')   #size=4)
    phone = fields.Char()   #size=4)
    address = fields.Char()   #size=4)
