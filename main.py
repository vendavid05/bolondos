def elso_moka():
    szam=0
    hiba = True
    while hiba:
        try:
            szam=int(input("Szám: "))
        except ValueError:
            print("Nem számot adtál meg!")
        else:
            hiba=False
    print(szam)


def hanyados():
    szam = 0 

    try: 
        szam = int(input("szam: "))
        szam2=int("meg 1 szam")
        eredmeny=szam/szam2
    except ValueError:
        print("nem számot adtál meg")
    except ZeroDivisionError:
        print("0 a hányados")
    else:
        print(eredmeny)
hanyados()

def listas():

    lista = [10,20,30]

    try:
        i = input("lista eleme: ")
        elem = print(lista[i])
    except IndexError:
            print("nincs ilyen ")
listas()

def hoho():
    try:
        f=open("szoveg.txt","r",encoding="Utf-8")
        taralom=f.readlines
    except FileNotFoundError:
        print("nincs ilyen fájl")
    else:
        print(taralom)
hoho()