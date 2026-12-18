from odoo import fields, models


class RpgClasse(models.Model):
    _name = 'rpg.classe'
    _description = 'Classe de personatge'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')
    es_mag = fields.Boolean(string='Usa mana (Mag)')
    vida_base = fields.Integer(string='Vida base', default=100)
    habilitat_ids = fields.Many2many('rpg.habilitat', string='Habilitats de classe')

    _name_unic = models.Constraint(
        'UNIQUE(name)',
        'Ja existeix una classe amb aquest nom.',
    )