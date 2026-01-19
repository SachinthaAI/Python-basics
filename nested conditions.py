age = int (input ("Enter your age"))
has_id = input ("Do you have a ID? Yes/no:")

if age >= 18 :
	if has_id == "yes":
		print ("Allowed")
	else:
		print ("Not allowed, No ID")
else:
	print ("Not Allowed , You are under age")