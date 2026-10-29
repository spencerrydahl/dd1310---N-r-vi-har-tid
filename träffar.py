class Träff:
    def __init__(self, namn, tider):
        self.namn = namn
        self.tider = tider

    def till_rad(self):
        return self.namn + ";" + ",".join(self.tider)
