{
    'name': 'Cartes de Personatge RPG',
    'version': '19.0.1.0.0',
    'summary': 'Personatges i gremis amb cartes estil Magic',
    'category': 'Productivity',
    'author': 'Hugo Lledó Val',
    'license': 'LGPL-3',
    'depends': ['base', 'web'],
    # Defineix els mateixos models que rpg_gestio: no poden conviure
    'excludes': ['rpg_gestio'],
    'data': [
        'security/ir.model.access.csv',
        'views/personatge_views.xml',
        'views/gremi_views.xml',
        'views/menus.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'rpg_cartes/static/src/css/rpg_styles.css',
        ],
    },
    'application': True,
    'installable': True,
}