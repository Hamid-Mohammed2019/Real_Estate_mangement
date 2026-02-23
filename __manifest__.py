{
    'name': 'Real Estate Management',
    'version': '1.0',
    'summary': 'Manage Properties, Owners, Clients, Contracts, Maintenance, and Financials',
    'description': 'Complete Real Estate Management System with Accounting, Maintenance, Dashboard, and Reports.',
    'author': 'Hamid',
    'category': 'Real Estate',
    'depends': ['base' ,'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
       'views/base_menu_view.xml',
       'views/property_view.xml',
       'views/property_heistery.xml',
       'views/owner_menu_view.xml',
       'views/tenant.xml',
       'views/contract_view.xml',
       'views/payment.xml',
       'reports/property_report.xml',
       
    ],
    
    'application': True,
}
