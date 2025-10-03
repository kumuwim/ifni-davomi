#1 masala 
sonlar=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
for son in sonlar:
    if son==15:
        print(son)
        break
    else:
        print(son)

#2 masala
for i in range (1,5):
    son1=int(input(f"{i}-sonni kiriting: "))
    if son1>0:
        print(son1)
    else:
        continue 

  

#3 masala
matn=input("matin kiriting: ")
for i in matn:
      for harf in i:
        if harf.lower() in "bcdfghjklmnpqrstvwxyz":
            print(harf)
      else:
        continue
      
#4 masala
for i in range (100):
     son=int(input(f"{i+1} sonni kiriting: "))
     if son%7==0:
        print("birinchi 7 ga bolinadigan sonlar")
        break
     else:
        continue
 







#5 masala
sonla=[5, 12, 7, -3, 8, 10]

for i in sonla:
    if i<0:
        break
    else:
        print(i)




 
 
