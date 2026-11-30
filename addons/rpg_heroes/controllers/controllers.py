# from odoo import http


# class RpgHeroes(http.Controller):
#     @http.route('/rpg_heroes/rpg_heroes', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/rpg_heroes/rpg_heroes/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('rpg_heroes.listing', {
#             'root': '/rpg_heroes/rpg_heroes',
#             'objects': http.request.env['rpg_heroes.rpg_heroes'].search([]),
#         })

#     @http.route('/rpg_heroes/rpg_heroes/objects/<model("rpg_heroes.rpg_heroes"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('rpg_heroes.object', {
#             'object': obj
#         })

