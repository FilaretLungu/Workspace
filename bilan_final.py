# Bilan final:Introduction à la programmation 

def valider_module(nom_etiudiant,nom_module):
    print(f"Felicitations'{nom_etiudiant} !")
    print(f"Le module'{nom_module}' est maintenant terminé.")
    return "Statut : SUCCES"

# Execution du bilan

resultat = valider_module("Filaret LUNGU", "Introduction à la programmation")
print(resultat)
