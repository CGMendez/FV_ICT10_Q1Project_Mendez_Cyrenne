from pyscript import display

# HEADER VARIABLES
restaurant_name = "RRC Raunts"
#display restaurant name in the HTML file with the id="header".
display(restaurant_name, target="header")

owner_name = "Owner: Cyrenne Grace P. Mendez"
#display owner's name in the same "header" section as the resto name.
display(owner_name, target="header")

year_established = 2025
#display the year the business was established/found.
#the f string is just used to format the entire phrase properly.
display(f"Est. {year_established}", target="header")

business_hours = "Opening Hours: 8:00 AM - 12:00 AM"
#display the resto's opening hours in the HTML file with the id="footer"

display(business_hours, target="footer")
