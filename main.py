#1-misol
h = input("Hujjat topshirish: ")
s = input("Suhbatdan o'tish: ")
t = input("Test sinovidan otish: ")

if t == "yo'q":
    print("Avvalo hujjatlaringizni topshiring.")
elif s == "yo'q":
    print("Suhbatdan o'tmadingiz.")
elif t == "yo'q":
    print("Test natijalari yetarli emas.")
elif t == "ha" and s == "ha" and t == "ha":
    print("Siz ishga qabul qilindingiz!")
else:
    print("Jarayon davom etmoqda.")

#2-misol
text = input("Salom bu mening yangi loyiham")

natija = ""
for soz in text.split():
    natija += soz[0]

print(natija)

#3-misol
royxat = [4, 7, 2, 5, 1, 10]
yangi = []

for i in range(len(royxat)):
    yangi.append(i * royxat[i])

print(yangi)

#4-misol
words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

birinchi = ""
ikkinchi = ""

for soz in words:
    if len(soz) > len(birinchi):
        ikkinchi = birinchi
        birinchi = soz
    elif len(soz) > len(ikkinchi):
        ikkinchi = soz

print("1-chi eng uzun so‘z:", birinchi)
print("2-chi eng uzun so‘z:", ikkinchi)

#5-misol
matn = input("So‘z kiriting: ")

for i in range(len(matn)):
    print(i + 1, "-", matn[i])


