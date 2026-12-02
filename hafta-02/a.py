mantar = int(input("kaç mantar yedin? "))
if mantar >= 1:
    print ("büyük mariosun!")
else:
    print ("hala küçük mariosun!")

buldun = input ("ne buldun? ")
if buldun == "yıldız":
    print ("yenilmezsin!")
else:
    print ("bu yıldız değil")

saniye = int(input ("kaç saniye kaldı? "))
if saniye < 100:
    print ("acele et!")
else:
    print ("zamanın var")