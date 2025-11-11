from odoo import models, fields


class PropertyHistory(models.Model):
    #model inherit type2
    _name = 'property.history'
    _description = 'property history'

    user_id=fields.Many2one('res.users')
    property_id=fields.Many2one('property')
    old_state=fields.Char()
    new_state=fields.Char()
    reason=fields.Char()
    line_ids=fields.One2many('property.history.line','history_id')
class PropertyHistoryLines(models.Model):
    _name = "property.history.line"

    area=fields.Float()
    history_id=fields.Many2one('property.history')
    description=fields.Char()



