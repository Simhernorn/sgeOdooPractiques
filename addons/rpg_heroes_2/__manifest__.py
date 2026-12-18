{
    'name': 'Gestió de Joc de Rol',
    'version': '19.0.1.0.0',
    'summary': 'Personatges, classes, missions i habilitats',
    'category': 'Productivity',
    'author': 'Hugo Lledó Val',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/classe_views.xml',
        'views/missio_views.xml',
        'views/habilitat_views.xml',
        'views/personatge_views.xml',
        'views/menus.xml',
    ],
    'demo': [
        'demo/dades.xml',
    ],
    'application': True,
    'installable': True,
}