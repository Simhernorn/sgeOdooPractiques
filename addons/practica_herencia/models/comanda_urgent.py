from odoo import _, api, fields, models


class ComandaUrgent(models.Model):
    """Herència per prototip: copia la definició en una taula nova."""
    _name = 'comanda.urgent'
    _inherit = 'restaurant.comanda'
    _description = 'Comanda urgent'

    recarrec_urgencia = fields.Float(string="Recàrrec d'urgència")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            nom = vals.get('name') or _('Nova')
            if not nom.startswith('URGENT/'):
                vals['name'] = 'URGENT/' + nom
        return super().create(vals_list)