from odoo import fields, models


class ComandaEspecial(models.Model):
    """Herència per delegació: _inherits cap a restaurant.comanda."""
    _name = 'comanda.especial'
    _description = 'Comanda especial'
    _inherits = {'restaurant.comanda': 'comanda_id'}

    comanda_id = fields.Many2one(
        'restaurant.comanda', string='Comanda base',
        required=True, ondelete='cascade', index=True,
    )
    regal_promocional = fields.Char(string='Regal promocional')