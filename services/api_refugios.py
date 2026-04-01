import requests
import math

class ServicioRefugios:

    @staticmethod
    def calcular_distancia(lat1, lon1, lat2, lon2):
        """Fórmula de Haversine para calcular distancia en kilómetros entre dos coordenadas"""
        R = 6371.0 # Radio de la Tierra en km
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return round(R * c, 1)

    @staticmethod
    def obtener_refugios_cercanos(lat_usuario, lon_usuario, radio_km=20):
        """Consulta a la API gratuita de OpenStreetMap para buscar refugios de animales"""
        radio_metros = radio_km * 1000

        # Consulta en lenguaje Overpass QL para buscar "animal_shelter"
        query = f"""
        [out:json];
        (
          node["amenity"="animal_shelter"](around:{radio_metros},{lat_usuario},{lon_usuario});
          way["amenity"="animal_shelter"](around:{radio_metros},{lat_usuario},{lon_usuario});
        );
        out center;
        """

        url = "http://overpass-api.de/api/interpreter"

        try:
            print("⏳ Consultando API de refugios...")
            response = requests.post(url, data={'data': query}, timeout=10)
            data = response.json()

            refugios = []
            for element in data.get('elements', []):
                tags = element.get('tags', {})

                # Extraer datos de la API
                nombre = tags.get('name', 'Refugio sin nombre registrado')
                calle = tags.get('addr:street', 'Dirección no disponible')

                # Coordenadas del refugio
                e_lat = element.get('lat') or element.get('center', {}).get('lat')
                e_lon = element.get('lon') or element.get('center', {}).get('lon')

                # Calcular a cuántos km está de ti
                distancia = ServicioRefugios.calcular_distancia(lat_usuario, lon_usuario, e_lat, e_lon)

                refugios.append({
                    "nombre": nombre,
                    "distancia": distancia,
                    "direccion": calle,
                    "imagen": "assets/placeholder.png", # Imagen por defecto
                    "lat": e_lat,
                    "lon": e_lon
                })

            # Ordenar los refugios del más cercano al más lejano
            refugios.sort(key=lambda x: x['distancia'])
            print(f"✅ Se encontraron {len(refugios)} refugios cercanos.")
            return refugios

        except Exception as e:
            print(f"❌ Error al conectar con la API: {e}")
            return []