# -*- coding: utf-8 -*-


{
    'name': 'Commission Plan',
    'version': '1.0',
    'category': 'Commission Plan',
    'summary': 'Commission Plan Module',
    'depends': ['base','product','crm','sale_management','sales_team'],
    'application': True,
    'installable': True,
    'sequence':13,
    'data': [
        'security/ir.model.access.csv',
        'views/crm_commission_views.xml',
        'views/sale_order_view.xml',
        'views/crm_team_view.xml',
        'views/res_user_view.xml',
        'views/crm_commission_menu.xml',

    ]
}

