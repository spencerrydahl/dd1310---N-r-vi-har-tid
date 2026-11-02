from träffar import Träff

def välj_träff():
    rader = []
    with open("träffar.txt", "r") as fil:
        for rad in fil:
            rad = rad.strip()
            delar = rad.replace(";", ",").split(",")
            rader.append(delar)
    i = 0
    while i < len(rader):
        print(f"{i+1}. {rader[i][0]}")
        i += 1
    val_av_träff = int(input("Skriv siffran bakom den träffen du vill välja?: "))
    vald_rad = rader[val_av_träff - 1]
    return vald_rad

def godkännd_tid(tid):
    """https://www.programmerapython.se/array/"""
    if len(tid) != 18:
        return False
    elif tid[2:5] != "/":
        return False
    elif tid[10:12] != " ":
        return False
    elif tid[15] != ":":
        return False

    dag = tid[0:2]
    månad = tid[3:5]
    år = tid[6:10]
    timme = tid[13:15]
    minut = tid[16:18]

    if not (dag.isdigit() or månad.isdigit() or år.isdigit()
            or timme.isdigit() or minut.isdigit()):
        return False
    elif (int(dag) > 31 or int(månad) > 12 or int(år) > 3000 or 
          int(år) < 2026 or int(timme) > 23 or int(minut) > 59):
        return False

    return True

def skapa_träff():
    print("Du har valt att skapa en träff.")
    träff_namn = input("Vad vill du att träffen ska heta?: ")
    while True:
        try:
            antal_förslag = int(input("Hur många förslag på tider har du?: "))
            break
        except ValueError:
            print("Ogiltigt val. Vänligen välj ett nummer")
    i = 0
    tider = []
    while i < antal_förslag:
        tid = input("Skriv en av tiderna här i formen dd/mm/yyyy - hh:mm?: ")
        if godkännd_tid(tid) == True:
            tider.append(tid)
            i += 1
            break
        else:
            print("Du skrev datum eller tid i fel format")
            break


    ny_träff = Träff(träff_namn, tider)
    return ny_träff

def ange_tid():
    print("Du har valt att ange när du kan.")
    namn = input("Vad heter du?: ")
    vald_rad = välj_träff()
    i = 1
    while i < len(vald_rad):
        tidkontroll = input("Kan du träffas vid följande datum och tid: " + vald_rad[i] + "?\n Svara antingen ja eller nej: ")
        with open("svar.txt", "a") as fil:
            if tidkontroll == "ja":
                fil.write(f"{vald_rad[0]};{namn};{vald_rad[i]}\n")
        i += 1

def summering():
    print("Du har valt att summera träffar.")
    vald_rad = välj_träff()
    tider_och_namn = {}
    with open("svar.txt", "r") as fil:
        for rad in fil:
            delar = rad.split(";")
            träff, namn, tid = delar
            if träff == vald_rad[0]:
                if tid not in tider_och_namn:
                    tider_och_namn[tid] = []
                tider_och_namn[tid].append(namn)
    antal_ja = 0
    bästa_tiden = ""
    for tid in tider_och_namn:
        antal = len(tider_och_namn[tid])
        if antal > antal_ja:
            antal_ja = antal
            bästa_tiden = tid
    if bästa_tiden == "":
        print("Ingen har svarat på denna träff")
    else:
        print(f"Bästa tiden: {bästa_tiden}\nDe som kan: {tider_och_namn[bästa_tiden]}")




def spara(träffar):
    with open("träffar.txt", "a") as fil:
        for träff in träffar:
            rad = träff.till_rad()
            fil.write(rad + "\n")


def huvudprogram():
    träffar = []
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
                ny_träff = skapa_träff()
                träffar.append(ny_träff)
            case 2:
                ange_tid()
            case 3:
                summering()
            case 4:
                print("Programmet avslutas och sparas.")
                spara(träffar)
                break
            case _:
                print("Ogiltligt val")
                continue
if __name__ == "__main__":
    huvudprogram()
