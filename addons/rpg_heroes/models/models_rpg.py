from odoo import models, fields, api


class RpgRegne(models.Model):
    _name = 'rpg.regne'
    _description = 'Regne'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')
    heroi_ids = fields.One2many('rpg.heroi', 'regne_id', string='Herois')


class RpgHabilitat(models.Model):
    _name = 'rpg.habilitat'
    _description = 'Habilitat'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')
    poder = fields.Integer(string='Poder', default=10)
    heroi_ids = fields.Many2many(
        'rpg.heroi', 'rpg_heroi_habilitat_rel', 'habilitat_id', 'heroi_id',
        string='Herois')


class RpgHeroi(models.Model):
    _name = 'rpg.heroi'
    _description = 'Heroi'

    name = fields.Char(string='Nom', required=True)
    classe = fields.Selection([
        ('guerrer', 'Guerrer'),
        ('mag', 'Mag'),
        ('arquer', 'Arquer'),
        ('lladre', 'Lladre'),
    ], string='Classe', default='guerrer')
    nivell = fields.Integer(string='Nivell', default=1)
    imatge = fields.Image(string='Imatge', max_width=512, max_height=512)
    data_creacio = fields.Date(string='Data de creació',
                               default=fields.Date.context_today)
    regne_id = fields.Many2one('rpg.regne', string='Regne')
    habilitat_ids = fields.Many2many(
        'rpg.habilitat', 'rpg_heroi_habilitat_rel', 'heroi_id', 'habilitat_id',
        string='Habilitats')
    poder_total = fields.Integer(string='Poder total',
                                 compute='_compute_poder_total', store=True)

    @api.depends('habilitat_ids.poder', 'nivell')
    def _compute_poder_total(self):
        for heroi in self:
            heroi.poder_total = heroi.nivell * 10 + sum(heroi.habilitat_ids.mapped('poder'))


class RpgAvaluador(models.Model):
    _name = 'rpg.avaluador'
    _description = 'Avaluador (verificació automàtica)'

    nom_model = fields.Char(string='Nom del model', required=True)
    ext_id = fields.Char(string='ID extern', required=True)
    requisit = fields.Selection([
        ('img', 'Imatge'),
        ('ref', 'Referència'),
        ('dat', 'Data Calculada'),
        ('m2m', 'Relació Many2many'),
    ], string='Requisit', required=True)