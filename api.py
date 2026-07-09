import requests

def get_data_from_api(city):
    url =f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return "Lanino: Lo lamento pero no encontramos esa ubicación. Elnina: Por favor, intenta más tarde"