from odoo import models, fields, api

class PurchaseCommittee(models.Model):
    _name = 'purchase.committee'
    _description = 'RFQ Committee'

    rfq_id = fields.One2many('local.create.rfq','committee_ids', string='RFQ', required=True, ondelete='cascade')
    name = fields.Char(string='Committee Name', required=True)
    member_ids = fields.Many2many('res.users', string='Committee Members')
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)