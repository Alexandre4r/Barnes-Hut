from config import MIN_NODE_SIZE

class Node:

    def __init__(self, x, y, L):
        self.com = (x+L/2,y+L/2) #centre de masse
        self.m = 0 # masse
        self.b_array = None #body dans la cellule
        self.x = x
        self.y = y
        self.L = L #taille
        self.child = None #tableau arbres fils
        self.nb_body = 0

    def __str__(self):
        if self.nb_body == 0:
            return ""
        if not(self.b_array is None):

            return f"{[body.__str__() for body in self.b_array]}"
        res=""
        for c in self.child:
            res += f"{c.__str__()},"
        return "{" + res[:-1] +"}"

    def subdivide(self):
        """
        Ajoute quatres fils a l'arbre
        """
        new_L = (self.L)/2
        self.child = [
            Node(self.x, self.y, new_L),
            Node(self.x + new_L, self.y, new_L),
            Node(self.x, self.y + new_L, new_L),
            Node(self.x + new_L, self.y + new_L, new_L)
        ]
        return


    def find(self, body):
        t = (self.L) / 2
        if body.y > self.y + t:
            if body.x > self.x + t:
                return 3
            else:
                return 2
        else:
            if body.x > self.x + t:
                return 1
            else:
                return 0

    def insert(self, body):

        #Cas arbre vide
        if self.nb_body == 0:
            self.b_array = [body]

        #cas limite(taille de l'arbre)
        elif self.L < MIN_NODE_SIZE:
            self.b_array.append(body)

        else:
            if self.b_array != None:
                self.subdivide()
                self.child[self.find(self.b_array[0])].insert(self.b_array[0])
                self.b_array = None
            self.child[self.find(body)].insert(body)

        self.nb_body += 1
        self.m += body.m
        return

    def center_of_mass(self):

        if self.b_array is not None:
            for body in self.b_array:
                self.com[0] += body.m * body.x
                self.com[1] += body.m * body.y
            self.com[0] /= self.m
            self.com[1] /= self.m

        elif self.child is not None:
            for child in self.child:
                child.center_of_mass()
                self.com[0] += child.m * child.com[0]
                self.com[1] += child.m * child.com[1]
            self.com[0] /= self.m
            self.com[1] /= self.m

        return








