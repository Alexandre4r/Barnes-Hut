class Body:

    def __init__(self, x, y, masse, vlc = (0,0)):
        self.x = x
        self.y = y
        self.m = masse
        self.vlc = vlc #tuple x y de la vitesse
        self.acc = (0,0) #tuple x y de l'acceleration

    def __str__(self):
        return f"(x:{round(self.x, 2)}, y:{round(self.y, 2)}, v:{round(10e5 * self.vlc[0], 2)}, {10e5 * round(self.vlc[1], 2)}, a:{10e12* round(self.acc[0], 2)}, {10e12*round(self.acc[1], 2)})"