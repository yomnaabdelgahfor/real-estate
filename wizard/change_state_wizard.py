from email.policy import default

from  odoo import models,fields

class ChangeState(models.TransientModel):
    _name = 'change.state'


    property_id=fields.Many2one('property')
    state=fields.Selection([
        ('draft','draft'),
        ('pending','pending'),
    ],default= 'draft')
    reason=fields.Char()

    def action_confirm(self):
        print('inside action confirm')
        if  self.property_id.state =='closed':
            self.property_id.state= self.state
            self.property_id.create_history_record('closed',self.state,self.reason)



