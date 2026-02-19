class vecteur :
    def __init__(self, coords = []):
        self.coords = coords
    
    def __str__(self):
        return str(self.coords)
    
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
    
    def meme_taille(self, v2):
        if len(self.coords) == len(v2.coords):
            return True
        return False
    
    def __add__(self, v2):
        rlt = vecteur()
        if self.meme_taille(v2) :
            for i in range(len(self.coords)):
                rlt.coords.append(self.coords[i] + v2.coords[i])
            return rlt
        raise ValueError("Pas la même dimension")
    
    def __sub__(self, v2):
        rlt = vecteur()
        if self.meme_taille(v2) :
            for i in range(len(self.coords)):
                rlt.coords.append(self.coords[i] - v2.coords[i])
            return rlt
        raise ValueError("Pas la même dimension")
    
    def produit_scalaire(self, v2):
        rlt = 0
        if self.meme_taille(v2):
            for i in range(len(self.coords)):
                rlt += self.coords[i] * v2.coords[i]
            return rlt
        print("Vecteurs pas de même taille")
    
    def produit_par_k(self,k):
        rlt = vecteur()
        for i in range(len(self.coords)):
            rlt.coords.append(self.coords[i] * k)
        return rlt
            
    def norme_vecteur(self):
        rlt = 0
        for i in range(len(self.coords)):
            rlt += self.coords[i] ** 2
        return rlt ** 0.5
    
    def normaliser_vecteur(self):
        norme = self.norme_vecteur()
        if norme != 0:
            return self.produit_par_k(1/norme)
        print("Vecteur nul, impossible à normaliser")
    
    def produit_vectoriel(self, v2):
        if len(self.coords)


if __name__ == "__main__":
    
    v1 = vecteur([1, 2, 3])
    v2 = vecteur([5, 4, 8])
    v8 = v1
    v3 = vecteur([])
    v4 = vecteur([])
    v5 = vecteur([])

    print(v3.estnul())
    print(v1.sont_egaux(v1, v8))
    print(v1.meme_taille(v2))
    

    v1 = vecteur([1, 2, 5])
    v1.normaliser_vecteur()
    print(v1)

    