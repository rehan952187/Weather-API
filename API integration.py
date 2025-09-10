import requests

city = input("Enter City Name:")
state = input("Enter State Name:")

complete_url='''http://api.openweathermap.org/geo/1.0/direct?q={},{},IN&limit=1&appid=bbd1ab6a3b933354da569cee3a385cee'''.format(city,state)
print(complete_url)

response = requests.get(complete_url)
print(response)

X=response.json()
print(X)

lat=X[0]['lat']
lon=X[0]['lon']

print(lat)
print(lon)

complete_url_2='''https://api.openweathermap.org/data/2.5/weather?q={},{},&appid=bbd1ab6a3b933354da569cee3a385cee'''.format(city,state)
print(complete_url_2)

weather_response = requests.get(complete_url_2)
print(weather_response)

weather_data = weather_response.json()
print(weather_data)


print("\n------ Current Weather ------")
print("City:", weather_data['name'])
print("Temperature:", weather_data['main']['temp']/10, "°C")
print("Feels Like:", weather_data['main']['feels_like']/10, "°C")
print("Weather:", weather_data['weather'][0]['description'])
print("Humidity:", weather_data['main']['humidity'], "%")
print("Wind Speed:", weather_data['wind']['speed'], "m/s")

