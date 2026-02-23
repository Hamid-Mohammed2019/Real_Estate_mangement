from odoo import models, fields,api
from odoo.exceptions import ValidationError



class Property(models.Model):
    _name = 'property'
    _description = 'property'
    _rec_name = 'name'
    _inherit=['mail.thread','mail.activity.mixin']
    ref=fields.Char(default='New' ,readonly=True)
    name = fields.Char(string="Property Name", required=True)
    ref = fields.Char(string="Reference", readonly=True, default='New')
    late=fields.Boolean()
    property_type = fields.Selection([('sale','Sale'),('rent','Rent')], string='Type', default='sale')
    status = fields.Selection([('new','New'),('available','Available'),('sold','Sold'),('rented','Rented'),('close','close')], string='Status', default='new', tracking=True)
    price = fields.Float(string='Price')
    area = fields.Float(string='Area (m²)')
    description = fields.Text(string='Description')
    image = fields.Binary(string='Image')
    owner_id = fields.Many2one('owner', string='Owner')
    contract_ids=fields.One2many('contract','property_id',string='contract property')
    postCode=fields.Integer(required=True,string="Post Code:")
    Date_avilablty=fields.Date(required=True,string="Date avilable:")
    sealing_price=fields.Float(required=True, string="sealing Price") 
    expted_price=fields.Float(requierd=True,string="expted price")
    garden_area=fields.Float()
    bedroom=fields.Integer(required=True)
    grach=fields.Boolean()
    garden=fields.Boolean()
    garden_orient=fields.Selection([
        ('north','North'),
        ('east','east'),
        ('south','south'),
        ('weast','weast'),
    ])
    diff=fields.Float('_compute_diff') 
    line_ids=fields.One2many('property.line','property_id')
    expted_sealing_date=fields.Date()
    
    def action_set_new(self):
        for rec in self:
            rec.create_property_heistery(rec.status,'new')
            rec.status='new'
    def action_available(self):
        for rec in self:
            rec.create_property_heistery(rec.status,'available')
            rec.status='available'
    def action_sold(self):
        for rec in self:
          rec.create_property_heistery(rec.status,'sold')

          rec.status='sold'
    def action_rented(self):
       for rec in self:
           rec.create_property_heistery(rec.status,'rented')

           rec.status='rented'
    def action_close(self):
       for rec in self:
           rec.create_property_heistery(rec.status,'close')

           rec.status ='close'
    # def check_expted_selaing_date(self):
    #     print('inside check sealing date')
        
       
    @api.depends('sealing_price','expted_price')
    
    def _compute_diff(self):
        for rec in self:
            rec.diff= rec.sealing_price -rec.expted_price
    @api.constrains('bedroom')
    def _check_bedrom_grater_zero(self):
      for rec in self:
          if rec.bedroom==0:
              raise ValidationError(' place add number valid')
    @api.model
    def create(self, vals):
      res = super(Property, self).create(vals)
      if res.ref == 'New':
        res.ref = self.env['ir.sequence'].next_by_code('property.seq') 
      return res
    def create_property_heistery(self, old_status, new_status):
     for rec in self:
        rec.env['property.heistery'].create({
            'user_id': rec.env.user.id,
            'property_id': rec.id,
            'old_status': old_status,   
            'new_status': new_status    
        })
          
    class Propertyline(models.Model):
        _name='property.line'
        property_id=fields.Many2one('property')
        area=fields.Float()
        description=fields.Text()
       
  
   