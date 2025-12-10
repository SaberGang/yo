import requests
import json
from datetime import datetime #chaque valeur est lié à un temps
import time

BASE = "http://10.194.69.214:3671"

sensor_id = 5       # Capteur MultiSensor 6
dimmer_id = 6       # Lampe ZE27



for i in range(10):


    #Lecture de luminance
    lum = requests.get(f"{BASE}/sensors/{sensor_id}/get_luminance").json()
    luminance = lum["value"] 
    print(f"[{i+1}] Luminance =", luminance)

    #Calculer valeur ampoule

    valeurAmpoule = int(luminance * 0.004)
    valeurAmpoule = max(0, min(int(valeurAmpoule),99)) #min 0 - max 99
    print("Valeur de l'ampoule =", valeurAmpoule)

    #Envoie de la valeur à l'ampoule
    liste = {"node_id": dimmer_id, "value" : valeurAmpoule}
    reponse = requests.post(f"{BASE}/dimmers/set_level", json=liste)

    #Save de la valeur ampoule

    with open ("ampoule_log.json", "a") as f:
        json.dump({"temps" : datetime.now().isoformat(), "light_bulb" : valeurAmpoule}, f)
        f.write("\n")

    #Save de la value dans fichier JSON

    with open("luminance_log.json","a") as f:
        json.dump({"Temps" : datetime.now().isoformat(), "luminance": luminance},f)
        f.write("\n")


    time.sleep(2) #ajout de délai entre les lectures



print("Operation terminee")