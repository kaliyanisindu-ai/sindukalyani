def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    return a / b

# pemanggilan fungsi
x = tambah(10, 5)
print("Hasil tambah:", x)

y = kurang(10, 5)
print("Hasil kurang:", y)

z = kali(10, 5)
print("Hasil kali:", z)

w = bagi(10, 5)
print("Hasil bagi:", w)


def prosedur_tambah(a, b):
    print("Tambah:", a + b)

def prosedur_kurang(a, b):
    print("Kurang:", a - b)

def prosedur_kali(a, b):
    print("Kali:", a * b)

def prosedur_bagi(a, b):
    print("Bagi:", a / b)


# pemanggilan prosedur
prosedur_tambah(8, 2)
prosedur_kurang(8, 2)
prosedur_kali(8, 2)
prosedur_bagi(8, 2)


def fungsiF(x):
    hitung = 2 * x
    return hitung

a = fungsiF(0)
print(a)

b = fungsiF(4)
print(b)

c = fungsiF(16)
print(c)

def fungsiA(x, y):
    return x + y

def fungsiB(x, y):
    return x * y

def fungsiC(x, y):
    return x / y

print(fungsiA(2, 3))
print(fungsiB(2, 3))
print(fungsiC(6, 3))