Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

- Nama sebagai key dan nomor sebagai value
|Nama    | Nomor Telpon|
|======================|
|Ari     | 081267888   |
|Dina    | 087677776   |

a = {}
a = {'Ari', '081267888', 'Dina', '087677776'}

- Tampilkan kontaknya Ari
print(a['Ari'])
    081267888

- Tambah kontak baru dengan nama Riko, nomor 087654544
a['Riko'] = '087654544'

- Ubah kotak Dina dengan nomor baru 088999776
a['Dina'] = '088999776'

- Tampilkan semua Nama
print(a.keys())
    dict_keys(['Ari', 'Dina', 'Riko'])

- Tampilkan semua Nomor
print(a.values())
    dict_keys(['081267888', '0888999776', '087654544'])

- Tampilkan daftar Nama dan Nomornya
print(a.items())
    dict_keys([('Ari', '081267888'), ('Dina', '088999776'), ('Riko', '087654544')])

- Hapus kontak Dina
del a['Dina']