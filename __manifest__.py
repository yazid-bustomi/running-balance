# -*- coding: utf-8 -*-
{
    'name': 'Account Running Balance',
    'version': '18.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Running Balance (Rekening Koran) on Journal Items',
    'description': """
        Menampilkan Running Balance (Rekening Koran) pada Journal Items.
        Balance dihitung secara dinamis sesuai filter yang aktif:
        - Saldo Awal + Debit - Credit per baris secara kumulatif
        - Filter per account
        - Dinamis mengikuti filter tanggal yang dipilih
    """,
    'author': 'A Yazid Bustomi',
    'depends': ['account'],
    'data': [
        'views/account_move_line_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'account_running_balance/static/src/js/running_balance.js',
            'account_running_balance/static/src/css/running_balance.css',
        ],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
