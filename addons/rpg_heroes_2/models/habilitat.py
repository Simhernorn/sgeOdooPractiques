from odoo import fields, models


class RpgHabilitat(models.Model):
    _name = 'rpg.habilitat'
    _description = 'Habilitat especial'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')
    tipus = fields.Selection(
        [('atac', 'Atac'), ('defensa', 'Defensa'), ('suport', 'Suport')],
        string='Tipus', default='atac', required=True)
    poder = fields.Integer(string='Poder', default=10)
    color = fields.Integer(string='Color')
    personatge_id = fields.Many2one(
        'rpg.personatge', string='Personatge', ondelete='set null')