# -*- coding: utf-8 -*-
{
    'name': 'Digizilla',
    'version': '19.0.1.0.4',
    'category': 'Custom',
    'summary': 'Digizilla Custom Module',
    'description': """
        Custom Odoo module for Digizilla technical assessment
    """,
    'author': 'Mahmoud',
    'depends': ['base', 'sale', 'mail'],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'views/digizilla_views.xml',
        'views/digizilla_menu.xml',
        'data/demo_data.xml',
        'reports/digizilla_report.xml',
        'reports/digizilla_report_template.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'digizilla_addon/static/src/js/digizilla_form.js',
            'digizilla_addon/static/src/js/digizilla_form.xml',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}