{
    'name': "AppOne",
    'author': "Sayed Ehab",
    'category': "",
    'version': '17.0.0.1.0',
    'depends': ['base','sale','account','mail'],
    'data': [  
        'views/base_menu.xml',
        'wizard/change_state_view.xml',
        'views/property_view.xml',
        'views/owner_view.xml',
        'views/tag_view.xml',
        'views/sale_order_view.xml',
        'security/secuiry.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/building_view.xml',
        'views/property_history.xml',
        'views/account_move_view.xml',
        'data/data.xml',
        'reports/property_reports.xml'

   ],
    'assets': {
        'web.assets_backend': ['app_one/static/src/css/property.css',
        'app_one/static/src/css/fonts.css',
        'app_one/static/src/components/listView/listView.js',
        'app_one/static/src/components/listView/listView.css',
        'app_one/static/src/components/listView/listView.xml',
        'app_one/static/src/components/formView/formView.js',
        'app_one/static/src/components/formView/formView.xml',
        #'app_one/static/src/css/components/formView/formView.css',
        ],

    },
    'application': True,
}