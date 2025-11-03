def egyedi_betuk(szoveg:str=""):
    # ide kell írni a megoldást ciklussal és elágazással
    betu_lista=[]
    i=0
    while i<len(szoveg):
        akt=szoveg[i]
        if (akt.isalpha()):
            akt=akt.lower()
            if not( akt in betu_lista):
                betu_lista.append(akt.lower())
        i+=1
    betu_lista.sort()
    return betu_lista

def betuk_szama_dict(szoveg:str=""):
   
    betu_szamlalo = {}  # ide gyűjtjük a betűket és az előfordulásaikat
    i = 0

    while i < len(szoveg):
        akt = szoveg[i]
        if akt.isalpha():
            akt = akt.lower()
            if akt in betu_szamlalo:
                betu_szamlalo[akt] += 1   # ha már benne van, növeljük a számlálót
            else:
                betu_szamlalo[akt] = 1    # ha még nincs benne, most tesszük bele
        i += 1

    # rendezzük a kulcsokat ábécé sorrendbe, és új szótárat készítünk belőlük
    rendezett = dict(sorted(betu_szamlalo.items()))

    return rendezett

def betuk_szama(szoveg:str=""):
   
    betu_szamlalo = {}  # ide gyűjtjük a betűket és az előfordulásaikat
    i = 0

    while i < len(szoveg):
        akt = szoveg[i]
        if akt.isalpha():
            akt = akt.lower()
            if akt in betu_szamlalo:
                betu_szamlalo[akt] += 1   # ha már benne van, növeljük a számlálót
            else:
                betu_szamlalo[akt] = 1    # ha még nincs benne, most tesszük bele
        i += 1

    # rendezzük a kulcsokat ábécé sorrendbe, és új szótárat készítünk belőlük
    rendezett = dict(sorted(betu_szamlalo.items()))

    return rendezett

def diagram_rajzolas_0(adatok: dict):
    kulcsok = list(adatok.keys())
    i = 0
    while i < len(kulcsok):
        betu = kulcsok[i]
        db = adatok[betu]
        print(f"{betu}: {'█' * db} ({db})")
        i += 1

def diagram_rajzolas(adatok: dict, mod: list):
    # Rendezés a dictionary-n belül
    if mod[0] == "abc":
        rendezett = dict(sorted(adatok.items(), key=lambda x: x[0], reverse=(mod[1] == "csokk")))
    else:
        rendezett = dict(sorted(adatok.items(), key=lambda x: x[1], reverse=(mod[1] == "csokk")))

    # Kirajzolás for ciklussal, elem objektumként kezelve
    for elem in rendezett.items():
        key = elem[0]
        value = elem[1]
        print(f"{key}: {'█' * value} ({value})")


def kerdes():
    print("Milyen sorrendben szeretnéd a diagramot látni?")
    print("1 - ABC sorrendben")
    print("2 - Gyakoriság szerint")
    valasz1 = input("Add meg a választ (1/2): ")
    if valasz1 == "1":
        elso = "abc"
    else:
        elso = "db"

    valasz2 = input("Növekvő (n) vagy csökkenő (c) sorrendben?: ")
    if valasz2.lower() == "n":
        masodik = "no"
    else:
        masodik = "csokk"

    return [elso, masodik]