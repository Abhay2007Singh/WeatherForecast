import os
import requests
from dotenv import load_dotenv
from typing import Dict, Any

#laod the private informations
load_dotenv()

#laoding the private information api key
API_KEY = os.getenv("OPENWEATHER_API_KEY")


#function to access the data
def response(area: str):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params: Dict[str, Any]= {
        "q": area,
        "appid": API_KEY
    }
    response = requests.get(url, params=params)
    
    data = response.json()
    if response.status_code == 200:
        show_weather(data)
    else:
        print(f"Error ocurren! {response.status_code}")


#To show the weather
def show_weather(data: Dict[Any,Any]):
    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    print(f"\nCity: {city}\ncountry: {country}\nTemperature: {temp}\nFeel like: {feels}\nHumidity: {humidity}")


#main function
def main():
    city=input("Enter the city name you want the weather\n:- ")
    if city.lower() == "quit":
        print("Thank you!\n\tGoodbye!")
    response(city)
    

if __name__ == "__main__":
    main()