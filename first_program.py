import re #Importing regex
Text = input("Plese give us your name and number") #Asking the user for their details 
numbers = re.findall(r"\d",Text) #Using findall() to extract digits (\d matches all digits 0-9)
if numbers:
    print("Please verify your number:",numbers)
else: 
    print("Please input a valid number:",numbers)
name = re.findall(r"\D",Text) #Using findall() to extract letters (\D matches non-digits)
if name:
    print("Please verify your name: ",name)
else:
    print("This is not a valid name.",name)
    