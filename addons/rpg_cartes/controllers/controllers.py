# from odoo import http


# class CartasMagic(http.Controller):
#     @http.route('/cartas_magic/cartas_magic', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cartas_magic/cartas_magic/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('cartas_magic.listing', {
#             'root': '/cartas_magic/cartas_magic',
#             'objects': http.request.env['cartas_magic.cartas_magic'].search([]),
#         })

#     @http.route('/cartas_magic/cartas_magic/objects/<model("cartas_magic.cartas_magic"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cartas_magic.object', {
#             'object': obj
#         })

