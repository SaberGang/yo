import requests
import json

BASE =  "https://pokeapi.co/api/v2"

ListPoke = []

while len(ListPoke) < 6 : 
    nom = input(f"Entrez le nom du pokemon {len(ListPoke)+1} : ").strip().lower() #Entrez le nom d'un  pokémon (en anglais) six fois
    if nom: 
        ListPoke.append(nom)

resultats = []

for pkm in ListPoke:
    
    #Récupération des types
    response = requests.get(f"{BASE}/pokemon/{pkm}")

    if response.status_code == 200:#requete réussi
        type_data = response.json()
        types = [t["type"]["name"] for t in type_data["types"]]

    else:
        print(f"Ce pokemon n'existe pas : {pkm}")
        types = []


    #Récupération des générations
    response2 = requests.get(f"{BASE}/pokemon-species/{pkm}")

    if response2.status_code == 200:
        species_data = response2.json()
        gen = species_data["generation"]["name"]

    else:
        gen = "N/A"

    #Regrouper les infos
    resultats.append({
        "nom": pkm,
        "types": types,
        "generation": gen
    })
        
#Save dans le JSON
with open("ListPokemon_data.json","w") as f:
    json.dump(resultats, f, indent=2)



print("Equipe pokemon crée avec succès ! ")


          
