def cek(pc):
    ram = int(pc[2])
    if pc[1] == "normal" and ram >= 8:
        return "Layak"
    return "Tidak Layak"

data = []
j = int(input("Jumlah PC: "))
for i in range(j):
    nama = input("Nama PC: ")
    status = input("Status: ")
    ram = input("RAM: ")
    data.append([nama, status, ram])
 
for pc in data:
    try:
        hasil = cek(pc)
    except ValueError:
        hasil = "Format RAM Kacau"
    print('{ "PC": "' + pc[0] + '", "Status": "' + hasil + '" }')

#eksep
