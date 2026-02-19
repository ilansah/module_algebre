from vecteur import *
class matrice:
    def __init__(self, data):
        self.data = data
    
    def __str__(self):
        res = "Matrice :\n"
        for i in range(len(self.data)):
             res += str(self.data[i]) + "\n"
        return res

    def est_matrice_nul(self):
        for v in self.data:
            if not v.estnul():
                return False
        return True
    
    def matrice_meme_dimension(self, m2):
        if len(self.data) != len(m2.data):
            return False
        for i in range(len(self.data)):
            if not self.data[i].meme_taille(m2.data[i]):
                return False
        return True
    
    def __add__(self, m2):
        if self.matrice_meme_dimension(m2):
            new_data = []
            for i in range(len(self.data)):
                new_data.append(self.data[i] + m2.data[i])
            return matrice(new_data)
        raise ValueError("Pas la même dimension")

    def __sub__ (self, m2):
        if self.matrice_meme_dimension(m2):
            new_data = []
            for i in range(len(self.data)):
                new_data.append(self.data[i] - m2.data[i])
            return matrice(new_data)
        raise ValueError("Pas la même dimension")

    

if __name__ == "__main__":
    v1 = vecteur([1, 2])
    v2 = vecteur([3, 4])
    m1 = matrice([v1, v2])
    
    v3 = vecteur([1, 0])
    v4 = vecteur([0, 1])
    m2 = matrice([v3, v4])
    
    print("M1:")
    print(m1)
    
    print("M2:")
    print(m2)
    
    m3 = m1 + m2
    print("M1 + M2:")
    print(m3)
    

