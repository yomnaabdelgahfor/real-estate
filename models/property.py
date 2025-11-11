from email.policy import default

from odoo import models, fields ,api
from odoo.exceptions import ValidationError
from odoo.tools.populate import compute
from datetime import timedelta


class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread','mail.activity.mixin']
    _sql_constraints =[
        #(name of constrain,validition,message if vaildation not run in that)
        ('unique_name','unique("name")','This name is exist')
    ]
    #many to 1 _id
    #many to many ,1to many _ids
    #
    line_ids=fields.One2many('property.line','property_id')
    owner_id=fields.Many2one('owner')
    tag_ids=fields.Many2many('tag')
    state=fields.Selection([
        ('draft','Draft'),
        ('pending','Pending'),
        ('sold','Sold'),
        ('closed','Closed'),
    ],default='draft')
    active = fields.Boolean(default=True)
    ref = fields.Char(readonly=1,default='New')   #size=4)
    name = fields.Char(required=1,default='New',translate=True)   #size=4)
    description = fields.Text()
    postcode =fields.Char(required=1)
    date_availability=fields.Date(tracking=1)
    is_late=fields.Boolean()
    expected_selling_date=fields.Date(tracking=1)
    expected_price=fields.Float()#digits=(0,5))
    selling_price=fields.Float()#digits=(0,5))
    diff=fields.Float(compute='_compute_diff', store=1, readonly=0)
    bedrooms=fields.Integer(tracking=1)
    living_area=fields.Integer()
    facades=fields.Integer()
    garage=fields.Boolean(groups="app_one.property_manger_group")
    garden=fields.Boolean()
    garden_area=fields.Integer()
    garden_orientation=fields.Selection([
        #('set in database','display to user')
        ('north','North'),
        ('south','South'),
        ('east','East'),
        ('west','West'),
    ],default='north')
    owner_address=fields.Char(related='owner_id.address',readonly=0)
    # related fields should have the same data type
    owner_phone=fields.Char(related='owner_id.phone',readonly=0)
    create_time=fields.Datetime(default=fields.Datetime.now())
    next_time=fields.Datetime(compute='_compute_next_time')


    def action_open_change_state_wizard(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.change_state_wizard_action')
        action['context']={'default_property_id':self.id}
        return  action


    @api.constrains('bedrooms')
    def _check_bedrooms_greater_zero(self):
        for rec in self:
            if rec.bedrooms == 0:
                raise ValidationError('please add valid number of bedrooms')
    def action_draft(self):
        for rec in self:
            rec.create_history_record(rec.state,'draft')
            print('inside draft action')#logic
            rec.state='draft'
            # rec.write({
            #     'state':'draft'
            # })
    def action_pending(self):
        for rec in self:
            rec.create_history_record(rec.state, 'pending')
            print('inside pending action')#logic
            rec.write({
              'state':'pending'
            })
    def action_sold(self):
        for rec in self:
            rec.create_history_record(rec.state, 'sold')
            print('inside sold action')#logic
            rec.write({
              'state':'sold'
            })
    def action_closed(self):
        for rec in self:
            rec.create_history_record(rec.state, 'closed')
            rec.state = 'closed'

    @api.depends("expected_price", "selling_price","owner_id.phone")#with compute fields=> ondepends => args(views fields simple,model field simple ,relational fields,all fields ) even change in method within view or another way from code or method
    def  _compute_diff(self):
        for rec in self:
            print(rec)
            print(">>> COMPUTE CALLED <<<")
            rec.diff=rec.expected_price-rec.selling_price
    @api.onchange('expected_price') #args views fields only simple fields names
    def _onchange_expected_price(self):
        for rec in self:
            print(rec)
            print(" inside _onchange_expected_price")
            return {
                'warning':{'title':'warning','message':'negative value','type':'notification'}
            }

    def check_expected_selling_date(self):
        property_ids= self.search([])
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date < fields.date.today():
                rec.is_late=True
    @api.depends('create_time')
    def _compute_next_time(self):
        for rec in self:
            if rec.create_time:
                rec.next_time=rec.create_time + timedelta(hours=6)
            else:
                rec.next_time =False
    #env
    # def action(self):
    #     print(self.env.user.login)#mail
    #     print(self.env.user.name)
    #     print(self.env.user.id)
    #     print(self.env.uid)
    #     print(self.env.company)
    #     print(self.env.company.name)
    #     print(self.env.company.id)
    #     print(self.env.context)
    #     print(self.env.cr)#database cursor
    #     print(self.env['owner'].create({
    #         'name' :'name one',
    #         'phone' :'010565952065',
    #     }))
    #     print(self.env['owner'].search([]))# Crud
    def action(self):#operator logical  ( &,|,!) operators =  != <  >  =>  =<  in like ilike  child of parent in ,write

        print(self.env['property'].search([('name','=','property 12'),('postcode','!=','534545')]))
    def action_open_related_owner(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.owner_action')
        view_id= self.env.ref('app_one.owner_view_form').id
        action['res_id']= self.owner_id.id
        action['views']= [[view_id,'form']]
        return action






    # crud operation methods (create rec, read,update, delete)
    # @api.model_create_multi
    # def create(self, vals):
    #     res = super(Property, self).create(vals)
    #     # res =super().create(self,vals) another way
    #     print("inside create method")
    #     # logic
    #     return res
    # #read
    # @api.model
    # def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
    #     res = super(Property, self)._search(domain, offset=0, limit=None, order=None, access_rights_uid=None)
    #     # res =super().create(self,vals) another way
    #     print("inside search method")
    #     # logic
    #     return res
    # #update
    #
    # def write(self, vals):
    #     res = super(Property, self).create(vals)
    #     # res =super().create(self,vals) another way
    #     print("inside write method")
    #     # logic
    #     return res
    # #delete
    # def unlink(self):
    #     res = super(Property, self).unlink()
    #     # res =super().create(self,vals) another way
    #     print("inside delete method")
    #     # logic
    #     return res


    #     adding sequence
    @api.model
    def create(self, vals):
        res = super(Property, self).create(vals)
        if res.ref == 'New':
           res.ref= self.env['ir.sequence'].next_by_code('property_seq')
        return res
    def create_history_record(self, old_state,new_state,reason=''):
        for rec in self:
            rec.env['property.history'].create({
                'user_id':rec.env.uid,
                'property_id':rec.id,
                'old_state':old_state,
                'new_state':new_state,
                'reason':reason or "",
                'line_ids': [(0,0,{'description':line.description,'area':line.area}) for line in rec.line_ids],    #(0==create,0==item, records not found,{value to create line} magic tuples command


            })



class PropertyLine(models.Model):
    _name = 'property.line'
    area=fields.Float()
    property_id=fields.Many2one('property')
    description=fields.Char()







