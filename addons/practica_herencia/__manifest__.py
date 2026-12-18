{
    'name': 'Restaurant - Comandes (Herència)',
    'version': '19.0.1.0.0',
    'summary': "Herència de classe, prototip i delegació en comandes de restauració",
    'author': "Hugo Lledó Val",
    'category': 'Services',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/comanda_views.xml',
        'views/comanda_urgent_views.xml',
        'views/comanda_especial_views.xml',
        'views/avaluador_views.xml',
        'views/menus.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}