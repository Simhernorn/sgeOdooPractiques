from odoo import fields, models


class RpgGremi(models.Model):
    _name = 'rpg.gremi'
    _description = 'Gremi'

    name = fields.Char(string='Nom', required=True)
    lema = fields.Char(string='Lema')
    personatge_ids = fields.Many2many('rpg.personatge', string='Membres')