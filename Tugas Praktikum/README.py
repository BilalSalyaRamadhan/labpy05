Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

Penjelasan Program

1. Struktur Data
Program menggunakan dictionary untuk menyimpan data mahasiswa:
data_mahasiswa = {
    "Nama": {
        "tugas": 90,
        "uts": 85,
        "uas": 88,
        "akhir": 87.35
    }
}


Dictionary dipilih karena:
- Mudah menyimpan data dengan pasangan key–value
- Akses data cepat berdasarkan nama
- Bisa diperbarui dan dihapus dengan sederhana

2. Perhitungan Nilai
Nilai akhir dihitung dengan rumus:
Akhir = (Tugas × 30%) + (UTS × 35%) + (UAS × 35%)


Fungsinya:
def hitung_nilai_akhir(tugas, uts, uas):
    return (tugas * 0.30) + (uts * 0.35) + (uas * 0.35)

3. Menu Program
Program menyediakan 5 menu utama:
- Tambah Data
- Ubah Data
- Hapus Data
- Tampilkan Semua Data
- Cari Data

Setiap menu memiliki proses input dan output sendiri.

4. Alur Program
- Program dimulai
- Menampilkan menu
- Pengguna memilih
- Program menjalankan fungsi sesuai pilihan
- Setelah selesai, kembali ke menu
- Keluar jika memilih nomor 6