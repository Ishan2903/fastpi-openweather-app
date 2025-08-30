from typing import Union
from fastapi import FastAPI
import requests
app = FastAPI()

@app.get("/weather/{city}")
def read_root(city: str):
    parameter = {"q": city,"appid": "API_KEY","units":"metric"}
    response = requests.get("https://api.openweathermap.org/data/2.5/weather",params=parameter)
    data = response.json()
    if response.status_code==200:
        return{
            "City" : data["name"],
            "Temperature" : data["main"]["temp"],
            "Humidity" : data["main"]["humidity"],
            "Weather" : data["weather"][0]["description"],
            "Wind Speed" : data["wind"]["speed"]
        }
    else:
        return {"Error" : response.status_code}
    


    
    
    