# from odoo import http


# class PracticaHerencia(http.Controller):
#     @http.route('/practica_herencia/practica_herencia', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/practica_herencia/practica_herencia/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('practica_herencia.listing', {
#             'root': '/practica_herencia/practica_herencia',
#             'objects': http.request.env['practica_herencia.practica_herencia'].search([]),
#         })

#     @http.route('/practica_herencia/practica_herencia/objects/<model("practica_herencia.practica_herencia"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('practica_herencia.object', {
#             'object': obj
#         })

