Hari = 4
match Hari:
    case 1:
        print("Senin")
    case 2:
        print("Selasa")
    case 3:
        print("Rabu")
    case 4:
        print("Kamis")
    case 5:
        print("Jum'at")
    case 6:
        print("Sabtu")
    case 7:
        print("Minggu")

Bulan = 11
match Bulan:
    case 1:
        print("Januari")
    case 2:
        print("Februari")
    case 3:
        print("Maret")
    case 4:
        print("April")
    case 5:
        print("Mei")
    case 6:
        print("Juni")
    case 7:
        print("Juli")
    case 8:
        print("Agustus")
    case 9:
        print("September")
    case 10:
        print("Oktober")
    case 11:
        print("November")
    case 12:
        print("Desember")

Bulan = 4
Hari = 3
match Hari:
    case 1 | 2 | 3 | 4 | 5 if Bulan ==4:
        print("Sekolah di Bulan April")
    case 1 | 2 | 3 | 4 | 5 if Bulan ==5:
        print("Sekolah di Bulan Mei")
    case _:
        print("No match")

#extend
max = int(input("jumlah bintang: "))
for i in range(max):
    for j in range(0, max - 1):
        print("*", end="")
print()

#belajar menghitung
a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))
operator = input("Masukkan operator (+,-,*,/): ")

match operator:
    case "+":
        Hasil = a + b
        print(f"Hasil dari {a} + {b} = {Hasil}")
    case "-":
        Hasil = a - b
        print(f"Hasil dari {a} - {b} = {Hasil}")
    case "*":
        Hasil = a * b
        print(f"Hasil dari {a} * {b} = {Hasil}")
    case "/":
     if b != 0:
        Hasil = a / b
        print(f"Hasil dari {a} / {b} = {Hasil}")
     else:
         print("Error: Pembagian dengan nol tidak bisa")
    case _:
        print("Operator tidak dikenal!")