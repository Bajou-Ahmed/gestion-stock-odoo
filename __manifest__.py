{
    'name': 'Gestion Stock',
    'version': '1.0',
    'summary': 'Module de gestion de stock avec site web',
    'author': 'Ahmed',
    'category': 'Inventory',
    'depends': ['base', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_views.xml',
        'views/menu.xml',
        'templates/website.xml',
    ],
    'installable': True,
    'auto_install': False,
}