{
    'name': 'project1',
    'version': '18.0.1.0.0',
    'category': 'Project',
    'summary': 'Integrazione Project, Contabilità Analitica e Purchase Order Lines',
    'description': 'Modulo per la visualizzazione avanzata di righe analitiche e righe d\'ordine di acquisto nel progetto.',
    'depends': ['project', 'purchase', 'analytic', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_views.xml'
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3'
}