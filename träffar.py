class Träff:
    """
    En klass med ett namn, förslagna tider och skapare.
    """
    def __init__(self, träffnamn, tider, skapare):
        """Skapar ett Träff-objekt.
        Inparametrar: self, träffnamn (str), tider (list), skapare (str)
        Returnerar: inget
        """
        self.träffnamn = träffnamn
        self.tider = tider
        self.skapare = skapare

    def till_rad(self):
        """Gör om träffen till en textrad som kan sparas i filen.
        Inparametrar: self
        Returnerar: str med formen skapare;träffnamn;tiderna
        """
        return self.skapare + ";" +  self.träffnamn + ";" + ",".join(self.tider)

    def bästa_tid(self, svar):
        """Räknar ihop poängen (ja 2, kanske 1) och väljer tiden med högst summa.
        Inparametrar: self, svar (list)
        Returnerar: [bästa tiden, en lista med namn som svarat ja, nej eller kanske],
                    eller [""] om ingen kan.
        """
        tider_och_namn = {}
        tider_och_poäng = {}

        for delar in svar:
            träff, namn, tid, poäng = delar
            if träff == self.träffnamn:         # Hoppar över svar till andra träffar, träff byts varje varv

                if tid not in tider_och_namn:   # Lägger till namnet under tiden, med en ny lista första gången tiden dyker upp.
                    tider_och_namn[tid] = []
                tider_och_namn[tid].append(namn)
                
                if tid not in tider_och_poäng:
                    tider_och_poäng[tid] = 0
                tider_och_poäng[tid] += int(poäng)

        bästa_poäng = 0
        bästa_tiden = ""

        for tid in tider_och_namn: 
            tidens_poäng = tider_och_poäng[tid]
            if tidens_poäng > bästa_poäng:
                bästa_poäng = tidens_poäng
                bästa_tiden = tid

        if bästa_tiden == "":
            return [""]
        return [bästa_tiden, tider_och_namn[bästa_tiden]]
    
