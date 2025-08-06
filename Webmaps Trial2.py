import folium


userlat = float(input("What is your latitude?"))
userlong = float(input("What is your longitude?"))
otherlat = float(input("What is their latitude?"))
otherlong = float(input("What is their longitude?"))

map = folium.Map(location=[userlat - 1, userlong - 1], zoom_start=6)
fg = folium.FeatureGroup(name="My Map")
fg.add_child(folium.Marker(location=[userlat, userlong], popup='You', icon=folium.Icon(color='green')))
fg.add_child(folium.Marker(location=[otherlat, otherlong], popup='Other', icon=folium.Icon(color='red')))

map.add_child(fg)

map.save("Map2.html")