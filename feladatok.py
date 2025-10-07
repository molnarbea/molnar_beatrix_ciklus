#generálj 10 számot, 20 és 100 között
import random
def veletlen():
    i=1
    while (i<=10):
        veletlen=random.random()*81+20
        print(veletlen)
        i+=1
    print(i)
#veletlen()

def erme():
    i=1
    fej=0
    iras=0
    lehetoseg=["fej", "írás"]
    while (i<=20):
        veletlen=random.choice(lehetoseg)
        print(veletlen,end=(', '))
        if veletlen=="fej":
            fej+=1
        else:
            iras+=1
        i+=1
    
    print(f"\nFej: {fej}, Írás: {iras}")
#erme()

def teli_ho():
    i=0
    fagy_felett=0
    osszesen=0
    max_ho=0
    elozo_ho=0
    veletlen_ho=0
    while (i<88):
        elozo_ho=veletlen_ho
        veletlen_ho=random.randint(-60,15)
        kulonbseg=abs(veletlen_ho-elozo_ho)
        if kulonbseg>max_ho:
            max_ho=kulonbseg
        print(veletlen_ho, end=", ")
        osszesen+=veletlen_ho
        if veletlen_ho>0:
            fagy_felett+=1
        i+=1
    print(f"\nFagy feletti napok száma: {fagy_felett}")
    print(f"Az átlag hőmérséklet: {osszesen/88:.2f}")
    print(f"Max különbség: {max_ho}")
teli_ho()