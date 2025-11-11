from odoo import models, fields


class Tag(models.Model):
    _name = 'tag'
    #property_ids= fields.One2many('property','owner_id')

    name = fields.Char(required=1)   #size=4)
   # phone = fields.Char()   #size=4)
    #address = fields.Char()   #size=4)
