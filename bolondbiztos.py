
lista = []

try:
    f=open("nevek.txt","r",encoding="Utf-8")
    taralom=f.readlines()
    f.close()

    index = int( input("Adj egy indexet:  "))
    eredmeny = taralom[index]
except IndexError:
    print("Nincs ekkora érték: ")
except ValueError:
    print("nem számot adtál meg")
except FileNotFoundError:
    print("nincs ilyen fájl")
else: 
    print(eredmeny)