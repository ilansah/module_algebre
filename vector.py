class vector :
    def __init__(self, coords):
        self.coords = coords

    def afficher_vecteur(self):
        print("Vecteur de coordonnées :", self.coords)
    
    def estnul(self):
        for coord in self.coords:
            if coord != 0:
                return False
        return True

    def sont_egaux(self, v1, v2):
        if len(v1.coords) != len(v2.coords):
            return False
        for i in range(len(v1.coords)):
            if v1.coords[i] != v2.coords[i]:
                return False
        return True
    
    def additionner_vecteur(self, v1, v2):
        if len(v1.coords) != len(v2.coords):
            raise ValueError("Pas la même dimension")
        for i in range(len(v1.coords)):
            self.coords.append(v1.coords[i] + v2.coords[i])
        return self
    
    def soustraire_vecteur(self, v1, v2):
        if len(v1.coords) != len(v2.coords):
            raise ValueError("Pas la même dimension")
        for i in range(len(v1.coords)):
            self.coords.append(v1.coords[i] - v2.coords[i])
        return self



if __name__ == "__main__":
    
    v1 = vector([1, 2, 3])
    v2 = vector([5, 4, 8])
    v8 = v1
    v3 = vector([]) 
    v4 = vector([])
    v5 = vector([])

    print(v3.estnul())
    v1.afficher_vecteur()
    v3.additionner_vecteur(v1, v2)
    v4.soustraire_vecteur(v1, v2)
    v3.afficher_vecteur()
    v4.afficher_vecteur()
    print(v1.sont_egaux(v1, v8))