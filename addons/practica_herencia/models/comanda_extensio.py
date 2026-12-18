from odoo import fields, models


class RestaurantComandaExtensio(models.Model):
    """Herència de classe (extensió): mateix _name, afegeix camps."""
    _inherit = 'restaurant.comanda'

    instruccions_lliurament = fields.Text(string='Instruccions de lliurament')