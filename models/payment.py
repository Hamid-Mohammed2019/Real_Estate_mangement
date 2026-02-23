from odoo import models, fields

class PropertyPayment(models.Model):
    _name = 'property.payment'
    _description = 'Property Payment'

    contract_id = fields.Many2one('contract', string='Contract', required=True)
    amount = fields.Float(string='Amount', required=True)
    payment_date = fields.Date(string='Payment Date')
    state = fields.Selection([('pending','Pending'),('paid','Paid')], default='pending')
