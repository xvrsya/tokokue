garis = "================================================================="
print (garis)
print ("                           CAKE STORE")
print(garis)
namapembeli = input("Masukkan nama pembeli = ")
jumlahbeli = int(input("Masukkan Jumlah Jenis Kue Yang ingin dibeli : "))
kode_list = []
nama_list = []
harga_list = []
jumlah_list = []
total_list = []

for i in range (jumlahbeli):
    print("\nData ke-{}".format (i + 1))
    kode = input("Masukkan Kode Kue yang ingin Dibeli : ").upper()
    jumlahkue = int(input ("Masukan jumlah kue yang ingin Dibeli : "))
    if kode == "O" :
        nama = "ONDE"
        hargaa = 2000
    elif kode == "R" :
        nama = "RISOL"
        hargaa = 2000
    elif kode == "RM" :
        nama = "RISOL MAYO"
        hargaa = 2500
    elif kode == "G" :
        nama = "GEMBLONG"
        hargaa = 2000
    elif kode == "B" :
        nama = "BOLU"
        hargaa = 2500
    else :
        print("KODE TIDAK ADA / SALAH")
        continue
    
    total = hargaa * jumlahkue
    
    kode_list.append(kode)
    nama_list.append(nama)
    harga_list.append(hargaa)
    jumlah_list.append(jumlahkue)
    total_list.append(total)

print (garis)
print ("                           SRI ONDE")
print(garis)
print("Nama Pembeli = ",namapembeli)
for i in range (jumlahbeli) :
    print("{:<3} {:<10} {:<15} {:>10} {:>10} {:>10}".format(
    i + 1, kode_list[i], nama_list[i],
    harga_list[i], jumlah_list[i], total_list[i]
))

print(garis)
print("{:<25} {:>10}".format("Total", sum(total_list)))

print(garis)
print("Terima kasih telah berbelanja ")
