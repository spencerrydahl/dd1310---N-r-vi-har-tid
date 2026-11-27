class Träff:
    def __init__(self, träffnamn, tider, skapare):
        self.träffnamn = träffnamn
        self.tider = tider
        self.skapare = skapare

    def till_rad(self):
        """https://www.w3schools.com/python/python_datetime.asp"""
        return self.skapare + ";" +  self.träffnamn + ";" + ",".join(self.tider)

    def bästa_tid(self, svar):
            tider_och_namn = {}
            for delar in svar:
                träff, namn, tid = delar
                if träff == self.träffnamn:
                    if tid not in tider_och_namn:
                        tider_och_namn[tid] = []
                    tider_och_namn[tid].append(namn)
            antal_ja = 0
            bästa_tiden = ""
            for tid in tider_och_namn:        
                antal_träffar = len(tider_och_namn[tid])
                if antal_träffar > antal_ja:
                    antal_ja = antal_träffar
                    bästa_tiden = tid
            if bästa_tiden == "":
                return [""]
            return [bästa_tiden, tider_och_namn[bästa_tiden]]
    
