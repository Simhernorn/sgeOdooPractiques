from odoo import fields, models


class RpgMissio(models.Model):
    _name = 'rpg.missio'
    _description = 'Missió'

    name = fields.Char(string='Nom', required=True)
    descripcio = fields.Text(string='Descripció')
    dificultat = fields.Selection(
        [('facil', 'Fàcil'), ('normal', 'Normal'), ('dificil', 'Difícil')],
        string='Dificultat', default='normal', required=True)
    recompensa_xp = fields.Integer(string='Recompensa (XP)', default=50)
    progres = fields.Float(string='Progrés')
    state = fields.Selection(
        [('esborrany', 'Esborrany'), ('activa', 'Activa'), ('completada', 'Completada')],
        string='Estat', default='esborrany', required=True)
    personatge_ids = fields.One2many(
        'rpg.personatge', 'missio_id', string='Personatges assignats')

    _progres_valid = models.Constraint(
        'CHECK(progres >= 0 AND progres <= 100)',
        'El progrés ha d\'estar entre 0 i 100.',
    )

    def action_activar(self):
        self.write({'state': 'activa'})

    def action_completar(self):
        self.write({'state': 'completada', 'progres': 100})

    def action_esborrany(self):
        self.write({'state': 'esborrany', 'progres': 0})