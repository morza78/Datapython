#Tipe data tuple

tuple_1 = (2, 3, 4)
tuple_2 = ("gino", "tari")
tuple_3 = (24, False, "Hallo")

print(tuple_1)

#fungsi tuple

#string ke tuple
alphabets = tuple("abcdefgh")
print(alphabets)

#list ke tuple
number = ([1, 2, 3, 4])
print(number)

#range ke tuple
r = range(0, 3)
rtuple = tuple(r)
print(rtuple)

#Tipe data dictionary
biodata_1 = {
    "Nama" : "reyhan","Umur" : "16","Hobi" : "main game"
}
print("Nama: %s" %(biodata_1["Nama"]))
print("Umur: %s" %(biodata_1["Umur"]))
print("Hobi: %s" %(biodata_1["Hobi"]))