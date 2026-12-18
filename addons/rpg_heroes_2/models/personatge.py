from odoo import api, fields, models
from odoo.exceptions import UserError


class RpgPersonatge(models.Model):
    _name = 'rpg.personatge'
    _description = 'Personatge'

    name = fields.Char(string='Nom', required=True)
    foto = fields.Image(string='Foto', max_width=1024, max_height=1024)
    classe_id = fields.Many2one('rpg.classe', string='Classe', required=True)
    es_mag = fields.Boolean(related='classe_id.es_mag')
    nivell = fields.Integer(string='Nivell', default=1)
    experiencia = fields.Float(string='Experiència')
    vida = fields.Integer(string='Vida', default=100)
    mana = fields.Integer(string='Mana', default=50)
    llegendari = fields.Boolean(string='Llegendari')
    state = fields.Selection(
        [('nou', 'Nou'), ('actiu', 'Actiu'), ('bloquejat', 'Bloquejat')],
        string='Estat', default='nou', required=True)

    habilitat_ids = fields.One2many(
        'rpg.habilitat', 'personatge_id', string='Habilitats')
    missio_id = fields.Many2one(
        'rpg.missio', string='Missió actual',
        domain="[('state', '=', 'activa')]")
    progres_missio = fields.Float(
        related='missio_id.progres', string='Progrés de la missió')
    historial_ids = fields.Many2many('rpg.missio', string='Missions completades')

    _vida_valida = models.Constraint(
        'CHECK(vida >= 0 AND vida <= 100)',
        'La vida ha d\'estar entre 0 i 100.',
    )

    @api.onchange('classe_id')
    def _onchange_classe_id(self):
        if self.classe_id:
            self.vida = min(self.classe_id.vida_base, 100)

    def action_activar(self):
        self.write({'state': 'actiu'})

    def action_bloquejar(self):
        self.write({'state': 'bloquejat'})

    def action_completar_missio(self):
        for personatge in self:
            missio = personatge.missio_id
            if not missio:
                raise UserError('El personatge no té cap missió assignada.')
            total = personatge.experiencia + missio.recompensa_xp
            # Cada 100 punts d'experiència es puja un nivell
            personatge.write({
                'nivell': personatge.nivell + int(total // 100),
                'experiencia': total % 100,
                'historial_ids': [fields.Command.link(missio.id)],
                'missio_id': False,
            })