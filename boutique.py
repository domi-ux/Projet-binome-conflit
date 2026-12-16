def calculer_total(prix, quantite):
    total = prix * quantite * 0.90 # Remise de 10%
    
    return total


print("Total :", calculer_total(1000, 2))