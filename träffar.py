class Träff:
    def __init__(self, träffnamn, tider):
        self.namn = träffnamn
        self.tider = tider

    def till_rad(self):
        """https://www.w3schools.com/python/python_datetime.asp"""
        rad = self.namn
        for tid in self.tider:
            rad += "," + tid.strftime("%Y-%m-%d %H:%M")
        return rad

    def bästa_tid(self, svar):
            tider_och_namn = {}
            for delar in svar:
                träff, namn, tid = delar
                if träff == self.namn:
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
    
