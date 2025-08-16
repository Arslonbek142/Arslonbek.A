#birinchi
for tuyacha in range(1, 22,2):
 if tuyacha % 2 != 0:
     print(tuyacha)

#ikkinchi
jami = 1
for i in range(5):
 son = int(input(f"{i+1}-sonni kiriting: "))
 jami += son
print("Yig'indisi:", jami)


#uchinchi
matn = input("Matn kiriting: ")
unlilar = "AEIOUO'"
for harf in matn:
 if harf in unlilar:
     print(harf, end="")


#tortinchi
a = int(input("Son kiriting: "))
faktorial = 1
for i in range(1, a+1):
 faktorial *= i
print("Faktorial:", faktorial)


#beshinchi
sonlar = [-5, 3, -2, 7, 0, 4, -1]
for son in sonlar:
 if son > 0:
     print(son)