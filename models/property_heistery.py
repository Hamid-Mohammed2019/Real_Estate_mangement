from odoo import models ,fields
class PropertyHeistery(models.Model):
    _name='property.heistery'
    user_id=fields.Many2one('res.users')
    property_id=fields.Many2one('property')
    old_status=fields.Char()
    new_status=fields.Char()
    