

#Basic vehicle maintenance checker
#Mileage based maintenance

#Getting details from users
Current_mileage = float(input("Enter your car's current mileage (in km) = "))


#Oil change
Last_oil_change = float(input("Mileage at last oil change = "))
if Current_mileage - Last_oil_change >= 5000:
	print("The oil needs to be changed")
else:
	print("Oil is fine")


#Brake inspection
#Brake pads check
Last_brake_pads =  float(input("Mileage at last pad change = "))
if Current_mileage - Last_brake_pads >= 20000:
	print("Brake pads need to be changed")
else:
	print("Brake pads are fine")


#Brake fluid check
Last_brake_fluid = float(input("Enter mileage at last brake fluid change = "))
if Current_mileage - Last_brake_fluid >= 15000:
	print("Brake fluid needs to be changed")
else:
	print("Brake fluid is fine")


#Tire rotation check
Tire_rotation = float(input("Last tire rotation = "))
if Current_mileage - Tire_rotation >= 10000:
	print ("Tires should be rotated")
else:
	print("Tire rotation is fine")
	
	
#Air filter check
Air_filter_check = float(input("Mileage when the air filter was last changed = "))
if Current_mileage - Air_filter_check >= 20000:
	print("Air filter needs to be changed or replaced")
else:
	print("Air filter is fine")


#Time-based maintenance
Current_year = int(input("Current year = "))

#Battery replacement
Last_battery_replacement = int(input("Enter year of last battery replacement = "))
if Current_year - Last_battery_replacement >= 2:
	print("Battery should be replaced")
else:
	print("Battery is fine")


#Rubber belts and hoses check
Last_Rubberbelts_and_Hosescheck = int(input("Enter Last year of Rubber belts and Hoses check = "))
if Current_year - Last_Rubberbelts_and_Hosescheck >= 3:
	print("Rubber belts and hoses should be inspected or replaced")
else:
	print("Rubber belts and hoses are fine")


#Coolant replacement
Last_coolant_replacement = int(input("Enter year of last coolant replacement = "))
if Current_year - Last_coolant_replacement >= 4:
	print("Coolant needs replacement")
else:
	print("Coolant is fine")

