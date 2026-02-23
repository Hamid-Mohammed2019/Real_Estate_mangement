from odoo import models, fields, api

class Contract(models.Model):
    _name = 'contract'
    _description = 'Contract'
    _rec_name = 'contract_number'
    _inherit=['mail.thread','mail.activity.mixin']

    contract_number = fields.Char(string='Contract Number', readonly=True, default='New')
    property_id=fields.Many2one('property',string='property')
    tenant_id = fields.Many2one('property.tenant', string='Tenant', required=True)

    start_date = fields.Date(string='Start Date', required=True)
    
    end_date = fields.Date(string='End Date')
    contract_type = fields.Selection([('sale','Sale'),('rent','Rent')], string='Type', default='sale')
    price = fields.Float(string='Price')
    state = fields.Selection([('draft','Draft'),('confirmed','Confirmed'),('done','Done')], default='draft')
    # @api.model
    # def create(self, vals):
    #     if vals.get('contract_number','New')=='New':
    #         vals['contract_number'] = self.env['ir.sequence'].next_by_code('real.estate.contract') or 'New'
    #     return super().create(vals)
