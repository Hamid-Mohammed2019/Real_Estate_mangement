from odoo import models, fields

class PropertyTenant(models.Model):
    _name = 'property.tenant'
    _description = 'Tenant'

    name = fields.Char(string='Tenant Name', required=True)
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    contract_ids = fields.One2many('contract', 'tenant_id', string='Contracts')
