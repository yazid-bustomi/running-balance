# Account Running Balance (Rekening Koran) - Odoo 18

## Deskripsi
Module ini menambahkan kolom **Running Balance (Rekening Koran)** pada tampilan Journal Items di Odoo 18.

## Cara Kerja

### Logika Perhitungan
```
Running Balance = Saldo Sebelum Periode + Debit - Credit (kumulatif per baris)
```

### Dinamis Mengikuti Filter
- **Filter Januari**: Running Balance dimulai dari saldo 1 Jan, dihitung baris per baris
- **Filter Mei**: Running Balance dimulai dari saldo 1 Mei, dihitung baris per baris
- **Per Account**: Setiap akun dihitung secara terpisah

### Contoh
```
Saldo sebelum filter:  Rp 10,000,000

Tgl         Debit           Credit          Running Balance
01 Jan      0               1,632,018       8,367,982
01 Jan      0               18,638,830      -10,270,848
13 Jan      22,243,529      0               11,972,681
```

## Instalasi

1. Copy folder `account_running_balance` ke direktori addons Odoo
2. Restart Odoo server:
   ```bash
   sudo systemctl restart odoo
   # atau
   python odoo-bin -c odoo.conf -u account_running_balance
   ```
3. Aktifkan mode developer: Settings → Technical → Activate Developer Mode
4. Install module: Apps → Search "Account Running Balance" → Install

## Cara Penggunaan

1. Buka **Accounting → Accounting → Journal Items**
2. Filter berdasarkan:
   - **Account**: Pilih akun (misal: 211111 Pajak - PPh 21)
   - **Tanggal**: Pilih periode (bulan, tahun, range custom)
3. Kolom **Running Balance** otomatis tampil dan dihitung sesuai filter

### Mengaktifkan Kolom (jika tidak muncul)
- Klik icon **⚙️ (Optional Columns)** di pojok kanan atas tabel
- Centang **Running Balance**

## Catatan Teknis

- Running Balance dihitung **real-time** (tidak disimpan di database)
- Saldo awal diambil dari semua transaksi **sebelum** tanggal pertama di filter
- Urutan baris: **tanggal ASC, kemudian ID ASC**
- Hanya menghitung transaksi dengan status **Posted**

## Kompatibilitas
- Odoo 18.0
- Modul: account (built-in)
