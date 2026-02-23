from odoo import models, fields,api

class Owner(models.Model):
    _name = 'owner'
    _description = 'Property Owner'
    _inherit=['mail.thread','mail.activity.mixin']
    ref=fields.Char(defualt='New', readonly=True)
    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    # property_ids = fields.One2many('property', 'owner_id', string='Properties')
    # @api.model()
    # def create(self,vals):
    #     res=super(property,self).create(vals)
    #     if res.ref=='New':
    #      res.ref= self.env['ir.sequence'].next_by_code('owner.seq')
    #      return res
