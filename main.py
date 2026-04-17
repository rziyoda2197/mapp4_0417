#1-misol
sonlar = [1, 2, 3, 4, 5]

kublar = list(map(lambda x: x**3, sonlar))
print(kublar)          # Natija: [1, 8, 27, 64, 125]

#2-misol
sozlar = ["salom", "dunyo", "python", "map"]

birinchi = list(map(lambda s: s[0], sozlar))
print(birinchi)        # Natija: ['s', 'd', 'p', 'm']

#3-misol
sonlar = [1, 2, 3, 4, 5, 6]

juft_toq = list(map(lambda x: "Juft" if x % 2 == 0 else "Toq", sonlar))
print(juft_toq)        # Natija: ['Toq', 'Juft', 'Toq', 'Juft', 'Toq', 'Juft']

#4-misol
a = [2, 3, 4, 5]
b = [10, 20, 30, 40]

kopaytma = list(map(lambda x, y: x * y, a, b))
print(kopaytma)        # Natija: [20, 60, 120, 200]

#5-misol
sonlar = [2, 3, 4, 5]
daraja = 3                     # masalan, 3-daraja (kub)

natija = list(map(lambda x: x ** daraja, sonlar))
print(natija)          # Natija: [8, 27, 64, 125]

#6-misol
def darajaga_ko_tar(x, daraja=2):
    return x ** daraja

sonlar = [2, 3, 4, 5]
print(list(map(lambda x: darajaga_ko_tar(x, 4), sonlar)))   # 4-daraja: [16, 81, 256, 625]
