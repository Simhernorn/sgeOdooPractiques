from odoo import fields, models


class RpgPersonatge(models.Model):
    _name = 'rpg.personatge'
    _description = 'Personatge'

    name = fields.Char(string='Nom', required=True)
    image = fields.Image(string='Imatge', max_width=512, max_height=512)
    classe = fields.Selection(
        [('guerrer', 'Guerrer'), ('mag', 'Mag'),
         ('lladre', 'Lladre'), ('arquer', 'Arquer')],
        string='Classe', required=True, default='guerrer')
    nivell = fields.Integer(string='Nivell', default=1)
    descripcio = fields.Text(string='Descripció')
    color = fields.Integer(string='Color')