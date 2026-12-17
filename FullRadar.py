import requests
import json
from datetime import datetime
from zoneinfo import ZoneInfo


SETTINGS_FILE = "FullRadarSettings.json"

def load_settings():
     default = {"language": "en", "name": None}
     try:
          with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
               data = json.load(file)
               if not isinstance(data, dict):
                    return default
               return {**default, **data}
     except (FileNotFoundError, json.JSONDecodeError, OSError):
          return default

def save_settings(settings):
     with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
          json.dump(settings, file, indent=4, ensure_ascii= False)

def gethour(name):
        now = datetime.now(ZoneInfo("America/Sao_Paulo"))
        if 12 <= now.hour and now.hour <= 18:
            greetings = "Good afternoon"
        elif 5 <= now.hour and now.hour <= 12:
            greetings = "Good Morning"
        elif 18 <= now.hour or now.hour <= 22:
            greetings = "Good Evening"
        else:
            greetings = "Good night!"
            
        return f"{greetings}, {name}!"


def load_ibge_cities():
     url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"
     try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return {str(city["id"]): city["nome"] for city in data}
     except Exception as e:
          print(f"Our System was not able to load the data from the IBGE due to the {e} error")
          return []


def saveuserlanguage(language_choice):
          with(open("FullRadarSettings.json", "w", encoding="utf-8")) as f:
               data = {"language": language_choice}
               json.dump(data, f)

def loaduserlanguage():
     try:
          with(open("FullRadarSettings.json", "r", encoding="utf-8")) as f:
               return json.load(f).get("language", "en")
     except FileNotFoundError:
          return "en"
     except json.JSONDecodeError:
          return "en"
     
def load_favorites():
       try:
             with (open("FullRadar.json", "r", encoding ="utf-8")) as file:
                   return json.load(file)
       except FileNotFoundError:
             return []

def save_data(favoritescities):
    with (open("FullRadar.json", "w", encoding="utf-8")) as file:
                json.dump(favoritescities,file, indent=4, ensure_ascii= False)


def nextdays(weatherdata, temp_symbol):
     print("-----Forecast of the Weather to the next 7 Days-----")
     max_temp = weatherdata["daily"]["temperature_2m_max"]
     min_temp = weatherdata["daily"]["temperature_2m_min"]
     datatime = weatherdata["daily"]["time"]
     rain = weatherdata["daily"]["precipitation_probability_max"]
     
     
     for i in range(7):
          MaxTemp = max_temp[i]
          MinTemp = min_temp[i]
          Data = datatime[i]
          Rain = rain[i]
          print(f"Next 7 days: Day : {Data} | Max Temp: {MaxTemp} {temp_symbol} | Min Temp : {MinTemp} {temp_symbol} | Rain: {Rain}%")

                         

def recommendedactivity(weatherdata, temp_unit):
     currenttemperature = weatherdata["current"]["temperature_2m"]
     currenthumidity = weatherdata["current"]["relative_humidity_2m"]
     currentwindspeed = weatherdata["current"]["wind_speed_10m"]
     currentprecipitation = weatherdata["current"]["precipitation"]

     if temp_unit == "fahrenheit":
        temp_c = (currenttemperature - 32 ) * 5 / 9
     else:
        temp_c = currenttemperature
        


     print("=====Recommended Activity=====")

     if temp_c > 30:
          print("🌤️ Running right now is not a good choice to your health! Please reconsider the chance to go outside.")
     elif currenthumidity <= 30:
          print("🔅 The humidity is too low. Please reconsider the chance to go outside!")
     elif temp_c <= 10:
          print("❄️ It seems that it is too cold outside")
     elif currentwindspeed >= 10:
          print("🍃 The wind speed is too high. Please reconsider the chance to start running outside!")
     elif currentprecipitation > 0:
          print("🌧️ It seems that can start raining in your local! Please take care of yourself!")
     else:
          print("🏃 All fine to go!")

     if temp_c > 30:
          print("🏋️Go to the gym right now isn´t a good choice, but if you go, take care of you and drink plenty of water!")
     elif currenthumidity <= 30:
          print("🏋️ Going to the gym it can be a little bit more hard because of the currently humidity, but if you want to go there, take care of your health!")
     elif currentprecipitation > 0:
          print(" 🏋️  It may can rain, so it´s better to get ready for that!")
     else:
          print(" 🏋️ All good to go, let´s head for it!")
    


def favoritecity(city, temp_unit, temp_symbol):
    geo = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
    answer = requests.get(geo)
    data = answer.json()

    if "results" in data and len(data["results"]) > 0:
          latitude = data["results"][0]["latitude"]
          longitude = data["results"][0]["longitude"]
          
          base_url = "https://api.open-meteo.com/v1/forecast"
          weatherapi = f"{base_url}?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_probability_max&hourly=temperature_2m,precipitation_probability,precipitation&temperature_unit={temp_unit}"
          weather2 = requests.get(weatherapi)
          weather2 = requests.get(weatherapi)
          weatherdata = weather2.json()
          
        
          currenttemperature = weatherdata["current"]["temperature_2m"]
          currenthumidity = weatherdata["current"]["relative_humidity_2m"]
          currentwindspeed = weatherdata["current"]["wind_speed_10m"]
          currentmaxtemperature = weatherdata["daily"]["temperature_2m_max"][0]
          currentmintemperature = weatherdata["daily"]["temperature_2m_min"][0]
          daysunrise = weatherdata["daily"]["sunrise"][0]
          currentprecipitation = weatherdata["current"]["precipitation"]
          apparenttemperature = weatherdata["current"]["apparent_temperature"]
          daysunset = weatherdata["daily"]["sunset"][0]
          maximumpossibleprecipitation = weatherdata["daily"]["precipitation_probability_max"][0]


          if temp_unit == "fahrenheit":
                temp_c = (currenttemperature - 32) * 5 / 9
                app_c = (apparenttemperature - 32) * 5 / 9
          else:
               temp_c = currenttemperature
               app_c = apparenttemperature
          
          print("-----Smart Warnings-----")
          if currentprecipitation > 0:
                print("High chances of rain, please take precautions.")
          else:
                print("No signal of rain right now, no need to worry")

          if currentwindspeed > 20:
                print("Warning: High wind speed detected (Above 20km/h), Please take care and avoid flat surface activities.")
          else:
                print("The wind speed is calm right now, no need to worry!")
                
          temperaturedifference = app_c - temp_c

          if temperaturedifference >= 2:
                print("HEAT STRESS WARNING: It seems that the apparent temperature is a little bit higher than the current temperature, please stay hydrated and avoid direct exposure to the sun.")

          if temp_c < 15:
                print("It seems the temperature is quite low, please make sure to wear jackets and coats to avoid it getting too cold.")

          if currenthumidity < 30:
                print("Oh, it seems the humidity is quite low, please make sure stay hydrated and avoid physical exercises for now!")
        

          print(f"Current Temperature: {currenttemperature} {temp_symbol}")
          print(f"Current Humidity: {currenthumidity}%")
          print(f"Current Wind Speed: {currentwindspeed}Km/h")
          print(f"Current Maximum Temperature: {currentmaxtemperature} {temp_symbol}")
          print(f"Current Minimum Temperature: {currentmintemperature} {temp_symbol}")
          print(f"Day Sunrise: {daysunrise}")
          print(f"Day Sunset: {daysunset}")
          print(f"Maximum Possible Precipitation: {maximumpossibleprecipitation}%")

          recommendedactivity(weatherdata, temp_unit)
          nextdays(weatherdata, temp_symbol)
          nexthours(weatherdata, temp_symbol)
          inmet_warnings()

    else:
        print("Oh, it seems that the city wasn´t found!")
       
def nexthours(weatherdata, temp_symbol):
     print("\n-----Precipitation of Rain in the next 24 hours-----")
     hours = weatherdata["hourly"]["time"]     
     rain_probability = weatherdata["hourly"]["precipitation_probability"]
     ammountofrain = weatherdata["hourly"]["precipitation"]
     temp_hourly = weatherdata["hourly"]["temperature_2m"]

     for number in range(24):
          formated_hour = hours[number].split("T")[1]
          print(f"Time: {formated_hour} | Temp: {temp_hourly[number]} {temp_symbol} | Rain: {rain_probability[number]}% | Ammount of Rain: {ammountofrain[number]} mm")                           


def inmet_warnings():
     print("\n Official INMET Warnings")
     uf = input("What is the UF (State) of your city? ").strip().upper()

     url = f"https://radarmeteorologico.com.br/api/v1/alertas?uf={uf}"

     try:
          response = requests.get(url)
          if response.status_code == 200:
            dados = response.json()
            
            
            if isinstance(dados,list):
                alertas = dados
            elif isinstance(dados,dict):
                 alertas = dados.get("alertas", [])
            else:
                 alertas = []
                 
            

            if not alertas:
                print(f"No active warnings in {uf}.")
            else:
                for alerta in alertas:
                        evento = alerta.get("evento", "Warning")
                        severidade = alerta.get("severidade", "Moderate")
                        descricao = alerta.get("descricao", "No description available")
                        inicio = alerta.get("inicio", "Unknown")
                        fim = alerta.get("fim", "Unknown")
                        total_cities = alerta.get("municipios_afetados", 0)
                        geocodes = alerta.get("geocodes", [])

                        riskslist = alerta.get("riscos", [])
                        firstrisklist = riskslist[0] if riskslist else "No risks listed"

                        instructionslist = alerta.get("instrucoes", [])
                        firstinstructionslist = instructionslist[0] if instructionslist else "No Instructions Listed"

                        if geocodes:
                            cities = [ibgecities.get(str(geocode), f"City´s Code: {geocode}") for geocode in geocodes[:50]]
                            print(f"Affected Cities: {cities}")
                        else:
                            print("None city got listed for this alert!")
                        
                        print(f"\n ⚠️ Warning! {evento}, {severidade}")
                        print(f" Total of Cities affected by it: {total_cities}")
                        print(f"When it Started: {inicio}")
                        print(f"When it Ends: {fim}")
                        print(f"Risks: {firstrisklist}")
                        print(f"Instructions: {firstinstructionslist}")
                        print(f"Description: {descricao}")


          else:
               print("Our System was not able to acess INMET Alerts right now.")

     except Exception as e:
          print(f"Our System was not able to acess INMET Alerts Right now due to the {e} Error")
                          

favoritiescities = load_favorites()
defaultlanguage = loaduserlanguage()
ibgecities = load_ibge_cities()
settings = load_settings()


if __name__ == "__main__":
    
    if not settings.get("name"):
     while True:
          name = input("What is your name? ").strip().capitalize()
          if name:
               settings["name"] = name
               save_settings(settings)
               break
          print("Invalid Name. Please could you try it again?")

    print(gethour(settings["name"]))    

    while True:
       
        print("=====Welcome to FullRadar=====")
        print("=====This program will help you to know the exactly forecast of the weather to your city!")
        print("==========MENU==========")
        
        menuchoice = input("What you would like to do? \n [1] Forecast of The Weather \n [2] Favorites Cities \n [3] Delete a Favorite City \n [4] Settings \n [5] Exit ").strip()
        
        try:
            if menuchoice == "4":
                settingschoice = input("Choice the Language that you would like to have: English [en] or Portuguese [pt] ").strip().lower()
                if settingschoice in ["en", "pt"]:
                    saveuserlanguage(settingschoice)
                    defaultlanguage = loaduserlanguage()
                    print(f"Language changed to: {settingschoice}")
                else:
                    print("Invalid Choice, please try it again!")
                    continue

            elif menuchoice == "5":
                print("No worries then! Have a nice day!")
                break


            elif menuchoice == "3":
                if not favoritiescities:
                    print("Oh it seems you don´t have any favorite city added yet!")
                else:
                    for index, city in enumerate(favoritiescities, 1):
                        print(f"{index} | {city}")
                    deletecity = int(input("Please type the number of the city that you would like to delete from your favorites list: "))
                    removedcity = favoritiescities.pop(deletecity - 1)
                    save_data(favoritiescities)
                    print(f"The city {removedcity} got deleted from your favorites list!")
                continue

            elif menuchoice == "2":
                print("=====Favorites Cities=====")
                
                if len(favoritiescities) == 0:
                    print("Oh it seems you don´t have any favorite city added yet!")
                else:
                    unit_choice = input("Would you like to see the Forecast in Celsius or Fahrenheit? (C/F) " ).upper().strip()
                                    
                    if unit_choice == "C":
                        temp_unit = "celsius"
                        temp_symbol = "°C"
                    elif unit_choice == "F":
                        temp_unit = "fahrenheit"
                        temp_symbol = "°F"
                    else:
                        print("Ops, it seems you typed something wrong")
                        continue
                    for index, city in enumerate(favoritiescities, 1):
                        print(f"{index}, {city}")
                        favoritecity(city, temp_unit, temp_symbol)
                        
                continue

            elif menuchoice == "1":
                city_name = input("Please type the city´s name that you would like to know the weather forecast: ").strip().capitalize()

                geo = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
                answer = requests.get(geo)
                data = answer.json()

                if "results" in data and len(data["results"]) > 0:
                    
                    if city_name not in favoritiescities:
                        favoritiescities.append(city_name)
                        save_data(favoritiescities)
                    
                    latitude = data["results"][0]["latitude"]
                    longitude = data["results"][0]["longitude"]

                    print(f" {city_name} is located at latitude {latitude} and Longitude {longitude}")

                    userforecastanswer = input("Do you want to know the weather forecast to that local? (Yes/No): ").strip().capitalize()

                    
                    if userforecastanswer == "Yes":

                        unit_choice = input("Would you like to see the Forecast in Celsius or Fahrenheit? (C/F) " ).upper().strip()
                        
                        if unit_choice == "C":
                            temp_unit = "celsius"
                            temp_symbol = "°C"
                        elif unit_choice == "F":
                            temp_unit = "fahrenheit"
                            temp_symbol = "°F"
                        else:
                            print("Ops, it seems you typed something wrong")
                            continue
                            
                        base_url = "https://api.open-meteo.com/v1/forecast"
                        weatherapi = f"{base_url}?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_probability_max&hourly=temperature_2m,precipitation_probability,precipitation&temperature_unit={temp_unit}"
                        weather2 = requests.get(weatherapi)
                        weatherdata = weather2.json()
                        
                        

                        currenttemperature = weatherdata["current"]["temperature_2m"]
                        currenthumidity = weatherdata["current"]["relative_humidity_2m"]
                        currentwindspeed = weatherdata["current"]["wind_speed_10m"]
                        currentmaxtemperature = weatherdata["daily"]["temperature_2m_max"][0]
                        currentmintemperature = weatherdata["daily"]["temperature_2m_min"][0]
                        daysunrise = weatherdata["daily"]["sunrise"][0]
                        currentprecipitation = weatherdata["current"]["precipitation"]
                        apparenttemperature = weatherdata["current"]["apparent_temperature"]
                        daysunset = weatherdata["daily"]["sunset"][0]
                        maximumpossibleprecipitation = weatherdata["daily"]["precipitation_probability_max"][0]
                        
                        if temp_unit == "fahrenheit":
                                        temp_c = (currenttemperature - 32) * 5 / 9
                                        app_c = (apparenttemperature - 32) * 5 / 9
                        else:
                                    temp_c = currenttemperature
                                    app_c = apparenttemperature
                        

                        print("-----Smart Warnings-----")

                        if currentprecipitation > 0:
                            print("High chances of rain, please take precautions.")
                        else:
                            print("No signal of rain right now, no need to worry")

                        if currentwindspeed > 20:
                            print("Warning: High wind speed detected (Above 20km/h), Please take care and avoid flat surface activities.")
                        else:
                            print("The wind speed is calm right now, no need to worry!")

                        
                        temperaturedifference = app_c - temp_c

                        if temperaturedifference >= 2:
                            print("HEAT STRESS WARNING: It seems that the apparent temperature is a little bit higher than the current temperature, please stay hydrated and avoid direct exposure to the sun.")

                        if temp_c < 15:
                            print("It seems the temperature is quite low, please make sure to wear jackets and coats to avoid it getting too cold.")

                        if currenthumidity < 30:
                            print("Oh, it seems the humidity is quite low, please make sure stay hydrated and avoid physical exercises for now!")
                        

                        print(f"Current Temperature: {currenttemperature} {temp_symbol}")
                        print(f"Current Humidity: {currenthumidity}%")
                        print(f"Current Wind Speed: {currentwindspeed}Km/h")
                        print(f"Current Maximum Temperature: {currentmaxtemperature} {temp_symbol}")
                        print(f"Current Minimum Temperature: {currentmintemperature} {temp_symbol}")
                        print(f"Day Sunrise: {daysunrise}")
                        print(f"Day Sunset: {daysunset}")
                        print(f"Maximum Possible Precipitation: {maximumpossibleprecipitation}%")

                        recommendedactivity(weatherdata, temp_unit)
                        nextdays(weatherdata, temp_symbol)
                        nexthours(weatherdata, temp_symbol)
                        inmet_warnings()

                    elif userforecastanswer == "No":
                        print("Okay, no problem then!")
                        continue
            
                else:
                    print("Invalid answer! Please try it again")
                    continue
            
            else:
                print("Invalid Answer! Please try it again" )
                continue
    
        except Exception as e:
            print("Oh something werid happened! Please wait a little bit and try it again")
            continue
            
        