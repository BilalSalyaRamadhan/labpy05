Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

data_mahasiswa = {}

def hitung_nilai_akhir(tugas, uts, uas):
    return (tugas * 0.30) + (uts * 0.35) + (uas * 0.35)

while True:
    print("\n=== MENU DATA MAHASISWA")
    print("1. Tambah Data")
    print("2. Ubah Data")
    print("3. Hapus Data")
    print("4. Tampilkan Data")
    print("5. Cari Data")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        nama = input("Nama Mahasiswa : ")
        tugas = float(input("Nilai Tugas : "))
        uts = float(input("Nilai UTS   : "))
        uas = float(input("Nilai UAS   : "))

        akhir = hitung_nilai_akhir(tugas, uts, uas)
        data_mahasiswa[nama] = {
            "tugas": tugas,
            "uts": uts,
            "uas": uas,
            "akhir": akhir
        }
        print("Data berhasil ditambahkan!")

    elif pilihan == "2":
        nama = input("Nama data yang ingin diubah: ")
        if nama in data_mahasiswa:
            tugas = float(input("Nilai Tugas baru : "))
            uts = float(input("Nilai UTS baru   : "))
            uas = float(input("Nilai UAS baru   : "))

            akhir = hitung_nilai_akhir(tugas, uts, uas)
            data_mahasiswa[nama].update({
                "tugas": tugas,
                "uts": uts,
                "uas": uas,
                "akhir": akhir
            })
            print("Data berhasil diperbarui!")
        else:
            print("Data tidak ditemukan!")

    elif pilihan == "3":
        nama = input("Nama data yang ingin dihapus: ")
        if nama in data_mahasiswa:
            del data_mahasiswa[nama]
            print("Data berhasil dihapus!")
        else:
            print("Data tidak ditemukan!")

    elif pilihan == "4":
        if data_mahasiswa:
            print("\n=== DAFTAR NILAI MAHASISWA ===")
            print("{:<20} {:<10} {:<10} {:<10} {:<10}".format(
                "Nama", "Tugas", "UTS", "UAS", "Akhir"
            ))
            for nama, nilai in data_mahasiswa.items():
                print("{:<20} {:<10} {:<10} {:<10} {:.2f}".format(
                    nama, nilai["tugas"], nilai["uts"], nilai["uas"], nilai["akhir"]
                ))
        else:
            print("Belum ada data!")

    elif pilihan == "5":
        nama = input("Masukkan nama yang dicari: ")
        if nama in data_mahasiswa:
            nilai = data_mahasiswa[nama]
            print("\nData ditemukan:")
            print(f"Nama  : {nama}")
            print(f"Tugas : {nilai['tugas']}")
            print(f"UTS   : {nilai['uts']}")
            print(f"UAS   : {nilai['uas']}")
            print(f"Akhir : {nilai['akhir']:.2f}")
        else:
            print("Data tidak ditemukan!")

    elif pilihan == "6":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Menu tidak tersedia!")