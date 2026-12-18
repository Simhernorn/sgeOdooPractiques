from odoo import fields, models


class RestaurantAvaluador(models.Model):
    _name = 'restaurant.avaluador'
    _description = "Registre d'avaluació de l'herència"
    _rec_name = 'nom_model'

    nom_model = fields.Char(string='Model creat', required=True)
    model_heretat = fields.Char(string='Model del qual hereta', required=True)
    tipus_herencia = fields.Selection(
        [('classe', 'Classe'), ('prototip', 'Prototip'), ('delegacio', 'Delegació')],
        string="Tipus d'herència",
        required=True,
    )