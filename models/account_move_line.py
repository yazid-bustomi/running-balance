# -*- coding: utf-8 -*-
from odoo import models, fields, api


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    running_balance = fields.Monetary(
        string='Running Balance',
        compute='_compute_running_balance',
        currency_field='company_currency_id',
        store=False,
    )

    def _compute_running_balance(self):
        """
        Compute running balance (rekening koran) per baris.
        Balance dihitung kumulatif: Saldo Sebelumnya + Debit - Credit
        Dimulai dari baris pertama sesuai filter yang aktif (tanggal & akun).
        """
        # Group lines by account untuk efisiensi
        account_lines = {}
        for line in self:
            acc_id = line.account_id.id
            if acc_id not in account_lines:
                account_lines[acc_id] = []
            account_lines[acc_id].append(line)

        for acc_id, lines in account_lines.items():
            # Ambil tanggal minimum dari lines yang sedang diproses
            dates = [l.date for l in lines if l.date]
            if not dates:
                for line in lines:
                    line.running_balance = 0.0
                continue

            date_from = min(dates)

            # Hitung saldo kumulatif dari semua lines pada account ini
            # yang sudah ada SEBELUM tanggal pertama di filter
            domain_before = [
                ('account_id', '=', acc_id),
                ('date', '<', date_from),
                ('parent_state', '=', 'posted'),
            ]
            before_data = self.env['account.move.line'].read_group(
                domain=domain_before,
                fields=['debit:sum', 'credit:sum'],
                groupby=[],
            )
            opening_balance = 0.0
            if before_data:
                opening_balance = (before_data[0].get('debit', 0.0) or 0.0) - \
                                  (before_data[0].get('credit', 0.0) or 0.0)

            # Sort lines berdasarkan tanggal, lalu id (urutan posting)
            sorted_lines = sorted(lines, key=lambda l: (l.date or fields.Date.today(), l.id))

            # Hitung running balance kumulatif
            cumulative = opening_balance
            for line in sorted_lines:
                cumulative += (line.debit or 0.0) - (line.credit or 0.0)
                line.running_balance = cumulative
