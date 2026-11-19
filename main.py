import datetime as dt
from träffar import Träff

def uppladdning_träffar():
    träffar = {}
    with open("träffar.txt", "r") as fil:
        for rad in fil:
            rad = rad.strip()
            delar = rad.replace(";", ",").split(",")
            i = 1
            tider = []
            while i < len(delar):
                tider.append(delar[i])
                träffar[delar[0]] = tider
                i += 1
    return träffar

def uppladdning_svar():
    svar = []
    with open("svar.txt", "r") as fil:
        for rad in fil:
            rad = rad.strip()
            delar = rad.split(";")
            svar.append(delar)
    return svar

def välj_träff(träffar):
    if len(träffar) == 0:
        print("Det finns inga träffar än.")
        return None

    namnlista = list(träffar)
    i = 0
    while i < len(träffar):
        print(f"{i+1}. {namnlista[i]}")
        i += 1
    while True:
            try:
                val = int(input("Skriv siffran bakom den träffen du vill välja?: "))
            except ValueError or IndexError:
                print("Ogiltigt val. Vänligen välj ett nummer")
                continue
            if val < 1 or val > len(namnlista):
                print("Ogiltigt val. Vänligen välj ett nummer mellan 1 och", len(namnlista))
            else:
                return namnlista[val - 1]


def godkännd_tid(tid):
    """https://www.geeksforgeeks.org/python/isoformat-to-datetime-python/"""
    if tid < dt.datetime.now():
        return False

    return True


def skapa_träff(träffar):
    print("Du har valt att skapa en träff.")
    träff_namn = input("Vad vill du att träffen ska heta?: ")
    while True:
        try:
            antal_tider = int(input("Hur många förslag på tider har du?: "))
            break
        except ValueError:
            print("Ogiltigt val. Vänligen välj ett nummer")
    i = 0
    tider = []
    while i < antal_tider:
        text = input("Skriv en av tiderna här i formen yyyy-mm-dd hh:mm?: ")
        try:
            tid = dt.datetime.strptime(text, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Du skrev datum eller tid i fel format")
        if godkännd_tid(tid) == True:
            tider.append(tid.strftime("%Y-%m-%d %H:%M"))
            i += 1

    ny_träff = Träff(träff_namn, tider)
    träffar[träff_namn] = tider


def ange_tid(träffar, svar):
    print("Du har valt att ange när du kan.")
    namn = input("Vad heter du?: ")
    träff = välj_träff(träffar)
    if träff is None:
        return

    for tid_text in träffar[träff]:
        tidkontroll = input(f"Kan du träffas vid: {tid_text} ?\n Svara ja eller nej: ")
        if tidkontroll.strip().lower() == "ja":
            svar.append([träff, namn, tid_text])

def summering(träffar, svar):
    print("Du har valt att summera träffar.\nVilken träff vill du summera?")
    summering_val = välj_träff(träffar)
    vald = Träff(summering_val, träffar[summering_val])
    slutsats = vald.bästa_tid(svar)
    if slutsats[0] == "":
        print("Ingen har svarat på denna träff")
    else:
        print(f"Bästa tiden: {slutsats[0]}\nDe som kan: {slutsats[1]}")


def spara_träffar(träffar):
    with open("träffar.txt", "w") as fil:
        for namn in träffar:
            fil.write(namn + "," + ",".join(träffar[namn]) + "\n")
        
def spara_svar(svar):
    with open("svar.txt", "w") as fil:
        for rad in svar:
            fil.write(";".join(rad) + "\n")

def huvudprogram():
    träffar = uppladdning_träffar()
    svar = uppladdning_svar()
    while True:
        try:
            val = int(input("Hej! Nedan kan du välja nummret du vill ha: \n"
                            "1. Skapa en träff\n"
                            "2. Svara på förfrångningar\n"
                            "3. Summera träffarna\n"
                            "4. Avlsuta och spara programmet\n"))
        except ValueError:
            print("Ogiltigt val. Vänligen välj ett nummer mellan 1 och 4.")
            continue
        match val:
            case 1:
                ny_träff = skapa_träff(träffar)
            case 2:
                ange_tid(träffar, svar)
            case 3:
                summering(träffar, svar)
            case 4:
                print("Programmet avslutas och sparas.")
                spara_träffar(träffar)
                spara_svar(svar)
                break
            case _:
                print("Ogiltligt val")
                continue
if __name__ == "__main__":
    huvudprogram()
