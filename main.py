import datetime as dt
from träffar import Träff

SVAR = "svar.txt"
TRAFFAR = "träffar.txt"

def uppladdning_träffar():
    """
    Läser in träffarna från filen.
    Inparametrar: Inga
    Returnerar: Dictionary med träffens namn (str) som nyckel och Träff-objekt som värde
    """
    träffar = {}
    try:
        with open(TRAFFAR, "r") as fil:
            for rad in fil:
                rad = rad.strip()
                delar = rad.replace(";" , ",").split(",")
                träffar[delar[1]] = Träff(delar[1], delar[2:], delar[0])
    except FileNotFoundError:
        pass
    return träffar


def uppladdning_svar():
    """
    Läser in träffarna från filen.
    Inparametrar: Inga
    Returnerar: Lista med svar, där varje svar är [träff, namn, tid, poäng] som strängar
    """
    svar = []
    try:
        with open(SVAR, "r") as fil:
            for rad in fil:
                rad = rad.strip()
                delar = rad.split("|")
                svar.append(delar)
    except FileNotFoundError:
        pass
    return svar


def spara_träffar(träffar):
    """Sparar alla träffar till filen.
    Inparametrar: träffar (dict)
    Returnerar: inget
    """
    with open(TRAFFAR, "w") as fil:
        for träff in träffar.values():
            fil.write(träff.till_rad() + "\n")

        
def spara_svar(svar):
    """Sparar alla svar till filen.
    Inparametrar: svar (list)
    Returnerar: inget
    """
    with open(SVAR, "w") as fil:
        for rad in svar:
            fil.write("|".join(rad) + "\n")


def välj_träff(träffar):
    """
    Visar alla träffar och låter användaren välja en.
    Inparametrar: träffar (dict)
    Returnerar: namnet på vald träff (str) eller None om inga träffar finns än
    """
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
                break
            if val < 1 or val > len(namnlista):
                print("Ogiltigt val. Vänligen välj ett nummer mellan 1 och", len(namnlista))
            else:
                return namnlista[val - 1]


def godkännd_tid(tid):
    """Kontrollerar att tiden inte passerat.
    Inparametrar: tid(datetime)
    Returnerar: True eller False
    """
    if tid < dt.datetime.now():
        return False

    return True


def skapa_träff(träffar, användare):
    """Skapar en ny träff och lägger till den i träffar.
    Inparametrar: träffar (dict), användare (str)
    Returnerar: inget
    """
    skapare = användare
    print("Du har valt att skapa en träff.")
    träff_namn = input("Vad vill du att träffen ska heta?: ")
    while True:
        try:
            antal_tider = int(input("Hur många förslag på tider har du?: "))
            break
        except ValueError:
            print("Ogiltigt val. Vänligen välj ett nummer")
            continue
    i = 0
    tider = []
    while i < antal_tider:
        tid_text = input("Skriv en av tiderna här i formen yyyy-mm-dd hh:mm?: ")
        try:
            tid = dt.datetime.strptime(tid_text, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Du skrev datum eller tid i fel format")
            continue
        if godkännd_tid(tid) == True:
            tider.append(tid.strftime("%Y-%m-%d %H:%M"))
            i += 1
        else:
            print("Tiden har redan passerat")

    träffar[träff_namn] = Träff(träff_namn, tider, skapare)


def ange_tid(träffar, svar, användare):
    """Låter användaraen svara ja, nej eller kanske på en träffs tider.
    Inparametrar: träffar (dict), svar (list), användare (str)
    Returnerar: inget
    """
    print("Du har valt att ange när du kan.")
    träff_namn = välj_träff(träffar)
    if träff_namn is None:
        return
    
    for tid in träffar[träff_namn].tider:
        tidkontroll = input(f"Kan du träffas vid: {tid} ?\n Svara ja, nej eller kanske: ")
        if tidkontroll.strip().lower() == "ja":
            svar.append([träff_namn, användare, tid, "2"])
        elif tidkontroll.strip().lower() == "kanske":
            svar.append([träff_namn, användare, tid, "1"])
        elif not tidkontroll.strip().lower() == "nej":
            print("Felaktigt svar räknas som nej")


def summering(träffar, svar, användare):
    """Skriver ut bästa tiden för en träff, om användaren skapat den.
    Inparamterar: träffar (dict), svar (list), användare (str)
    returnerar: inget
    """
    print("Du har valt att summera träffar")
    summering_val = välj_träff(träffar)

    if summering_val is None:
        return
    vald = träffar[summering_val]
    if användare == vald.skapare:
        svar_tal = []
        for träff, namn, tid, poäng in svar:
            svar_tal.append([träff, namn, tid, int(poäng)])
        slutsats = vald.bästa_tid(svar_tal)
        if slutsats[0] == "":
            print("Ingen har svarat på denna träff")
        else:
            print(f"Bästa tiden: {slutsats[0]}\nDe som kan: {slutsats[1]}")
    else:
        print("Endast den som skapat träffen kan summera den.")


def byt_användare():
    """Frågar efter ett nytt användarnamn.
    Inparametrar: inget
    Returnerar det nya namnet (str)"""
    ny_användare = input("Vad heter den nya användaren?:")
    return ny_användare


def huvudprogram():
    """Visar huvudmenyn och kör programmet till användaren avslutar.
    Inparametrar: inget
    Returnerar: inget"""
    träffar = uppladdning_träffar()
    svar = uppladdning_svar()
    användare = input("Hej och välkommen till bokningsprogrammet!\nVad heter du?: ")
    while True:
        try:
            val = int(input("Välj ett alternativ 1-5: \n"
                            "1. Skapa en träff\n"
                            "2. Svara på förfrågningar\n"
                            "3. Summera träffarna\n"
                            "4. Byt användare\n"
                            "5. Avsluta och spara programmet\n"))
        except ValueError:
            print("Ogiltligt val. Vänligen välj ett nummer mellan 1 och 5.")
            continue
        match val:
            case 1:
                ny_träff = skapa_träff(träffar, användare)
            case 2:
                ange_tid(träffar, svar, användare)
            case 3:
                summering(träffar, svar, användare)
            case 4:
                användare = byt_användare(användare)
                print("Hej " + användare + "!")
            case 5:
                print("Programmet avslutas och sparas.")
                spara_träffar(träffar)
                spara_svar(svar)
                break
            case _:
                print("Ogiltligt val")
                continue
if __name__ == "__main__":
    huvudprogram()
