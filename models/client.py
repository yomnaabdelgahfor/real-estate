from odoo import models, fields


class Client(models.Model):
    #model inherit type2
    _name = 'client'
    _inherit = 'owner'

