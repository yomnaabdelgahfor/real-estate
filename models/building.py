from odoo import models, fields

class Building(models.Model):

    _name = 'building'
    _description = 'building'
    #_rec_name = 'num'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    num=fields.Integer()
    code=fields.Char()
    description=fields.Text()
    name=fields.Char() # reserved field name
    active=fields.Boolean(default=True) # reserved field name for  archiving and not arch



