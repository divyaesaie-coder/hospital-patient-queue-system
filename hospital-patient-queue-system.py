#Develop a Python program to calculate ride fare based on distance, ride type, and peak/non-peak timing.
patient=[]
while True:
	print("1)Add patient:")
	print("2)Call patient:")
	print("3)Waiting List:")
	print("4)Exit:")
	ch=input("Choose:")
	if ch=="1":
		name=input("Enter the name:")
		situation=input("Enter emergency /normal:")
		patient.append([name,situation])
	if ch=="2":
			for p in patient:
				if p[1]=="emergency":
					print("Calling",p[0])
					patient.remove(p)
					break
			else:
				if patient:
					p=patient.pop(0)
					print("Calling normal patients",p[0])
				else:
					print("No patients")
	if ch=="3":
		print(patient)
	if ch=="4":
		print("Thank you")
		break
