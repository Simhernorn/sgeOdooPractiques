from odoo import fields, models


class RestaurantComanda(models.Model):
    _name = 'restaurant.comanda'
    _description = 'Comanda de restauració'

    name = fields.Char(string='Referència', required=True)
    data_comanda = fields.Datetime(string='Data de la comanda', default=fields.Datetime.now)
    estat = fields.Selection(
        [('esborrany', 'Esborrany'), ('enviat', 'Enviat'), ('lliurat', 'Lliurat')],
        string='Estat',
        default='esborrany',
        required=True,
    )