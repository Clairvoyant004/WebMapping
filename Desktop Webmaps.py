from tkinter import *
import folium
from geopy.geocoders import Nominatim
import webbrowser

window = Tk()
window.wm_title("Web Mapper")
geolocator = Nominatim(user_agent='my_application')

def create():
    ucity = user_city.get()
    ocity = other_city.get()
    uloc = geolocator.geocode(ucity)
    oloc = geolocator.geocode(ocity)
    ulat = uloc.latitude
    ulong = uloc.longitude
    olat = oloc.latitude
    olong = oloc.longitude
    map = folium.Map(location=[ulat - 1, ulong - 1], zoom_start=6)
    fg = folium.FeatureGroup(name="My Map")
    fg.add_child(folium.Marker(location=[ulat, ulong], popup='You', icon=folium.Icon(color='green', icon='house', prefix='fa')))
    fg.add_child(folium.Marker(location=[olat, olong], popup='Other', icon=folium.Icon(color='red', icon='truck', prefix='fa')))

    map.add_child(fg)
    map.save("GUIWEB.html")
    webbrowser.open("GUIWEB.html")
    e1.delete(0,END)
    e2.delete(0,END)

l1 = Label(window,text="User City")
l1.grid(row=0,column=0)

l2 = Label(window,text="Other City")
l2.grid(row=0,column=2)


user_city = StringVar()
e1 = Entry(window,textvariable=user_city)
e1.grid(row=0,column=1)

other_city = StringVar()
e2 = Entry(window,textvariable=other_city)
e2.grid(row=0,column=3)


b1 = Button(window, text="Create Map", command=create, bg="blue")
b1.grid(row=5,column=1)

window.mainloop()