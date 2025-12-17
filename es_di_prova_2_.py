
import httpx
import matplotlib.pyplot as plt
import folium
import numpy as np
import pandas as pd
url_dataset = "https://gabrielecocchetti.it/hosting/tpi/meteoriti17122025.json"
try:
    response = httpx.get(url_dataset)
    response.raise_for_status() # Solleva un'eccezione per codici di stato HTTP errati
    dati_meteoriti = response.json()
    print("Dati scaricati con successo!")
    # Possiamo stampare il numero di meteoriti scaricati per verifica
    print(f"Numero di meteoriti: {len(dati_meteoriti)}")
except httpx.HTTPStatusError as exc:
    print(f"Errore HTTP: {exc}")
except httpx.RequestError as exc:
    print(f"Errore di richiesta: {exc}")

print(dati_meteoriti[0].keys())



masse_float = []
anni_int = []

for item in dati_meteoriti:
    mass_str = item.get('mass')
    year_str = item.get('year')

    current_mass = None
    current_year = None

    if isinstance(mass_str, (int, float)):
        current_mass = float(mass_str)
    elif isinstance(mass_str, str) and mass_str.replace('.', '', 1).isdigit():
        current_mass = float(mass_str)


    if year_str is not None:
        try:
        
            temp_year = float(year_str)
            current_year = int(temp_year)
        except ValueError:
            year_part = str(year_str).split('-')[0]
            if year_part.isdigit():
                current_year = int(year_part)
    if current_mass is not None and current_year is not None:
        masse_float.append(current_mass)
        anni_int.append(current_year)

plt.figure(figsize=(10, 6))
plt.scatter(anni_int, masse_float, alpha=0.5)
plt.xlabel("Anno di Ritrovamento")
plt.ylabel("Massa (g)")
plt.title("Relazione tra Massa e Anno di Ritrovamento dei Meteoriti")
plt.grid(True)
plt.show()


plt.figure(figsize=(10, 6))
plt.hist(masse_float, bins=50, edgecolor='black', log=True) 
plt.xlabel("Massa (g)")
plt.ylabel("Frequenza (Scala Logaritmica)")
plt.title("Distribuzione delle Masse dei Meteoriti")
plt.grid(axis='y', alpha=0.75)
plt.show()



df_meteoriti = pd.DataFrame(dati_meteoriti)
df_meteoriti['lat'] = pd.to_numeric(df_meteoriti['lat'], errors='coerce')
df_meteoriti['long'] = pd.to_numeric(df_meteoriti['long'], errors='coerce')
df_meteoriti_geoloc = df_meteoriti.dropna(subset=['lat', 'long'])
media_lat = np.nanmean(df_meteoriti_geoloc['lat'])
media_lon = np.nanmean(df_meteoriti_geoloc['long'])
mappa_meteoriti = folium.Map(location=[media_lat, media_lon], zoom_start=2)
for index, row in df_meteoriti_geoloc.iterrows():
    lat = row['lat']
    lon = row['long']
    nome = row['name']
    folium.Marker([lat, lon], popup=nome).add_to(mappa_meteoriti)
mappa_meteoriti
mappa_meteoriti.save("mappa_meteoriti.html")
print("Mappa salvata in mappa_meteoriti.html")
 