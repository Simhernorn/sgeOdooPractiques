# from odoo import http


# class RpgHeroes2(http.Controller):
#     @http.route('/rpg_heroes_2/rpg_heroes_2', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/rpg_heroes_2/rpg_heroes_2/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('rpg_heroes_2.listing', {
#             'root': '/rpg_heroes_2/rpg_heroes_2',
#             'objects': http.request.env['rpg_heroes_2.rpg_heroes_2'].search([]),
#         })

#     @http.route('/rpg_heroes_2/rpg_heroes_2/objects/<model("rpg_heroes_2.rpg_heroes_2"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('rpg_heroes_2.object', {
#             'object': obj
#         })

