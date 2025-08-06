from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent='my_application')

city = 'New York'
location = geolocator.geocode(city)

print(type(location.latitude))
print(location.longitude)