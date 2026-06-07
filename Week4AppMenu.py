from datetime import datetime

menuDict = {
    "welcomeMsg": "Elvmel6486's Excel Spreadsheet Automation Menu",
    "optionMenu": "Choose a number from the following options\n1. Input Data\n2. View Current Data\n3. Generate Report"
}

print(menuDict["welcomeMsg"])
print(menuDict["optionMenu"])

#The next line retrieves the inputted option and stores into the variable called <choice>
choice = int(input())

#This function appends data to a csv file.
def insertData (path, data):
    try:
        with open(path, "a") as file:
            file.write(data + "\n")
    except:
        print("Error writing to file")

#This function displays the filepath and the data from the file.
def viewData(path):
    try:
        print(f"The file: {path}")
        
        with open(path, "r") as file:
            print(file.read())
    except:
            print("Error reading from file")

def convertData(highTemp):
    tempConversion = (highTemp - 32) * 5/9
    return tempConversion

def getInput():
    entries = int(input("How many entries are you inputting? "))
    
    for entry in range(entries):
        try:
            dateInput = input("Enter a date: ")
            highTemp = float(input("Enter the highest temp for the inputted date: "))
            
            #The line below creates a variable called convertedTemp that stores the result of the convertData function. 
            #This requires the highTemp user input, and returns the variable tempConversion after it does the calculation from Fahrenheit to Celsius.
            convertedTemp = convertData(highTemp)
            
            data = f"{dateInput}, {highTemp}, {convertedTemp}"
            insertData("ZooData.csv", data)
            
            print(f"The following was saved at {datetime.now()}: {data}\n")
            
        except:
            print("Error")
            


if choice < 1 or choice > 3:
    print("Error: invalid choice selected")
else:
    print(f"You selected {choice} at {datetime.now()}")
    
    if choice == 1:
        getInput()
        
    elif choice == 2:
        viewData("ZooData.csv")
        
    else:
        print("Error: The chosen functionality is not implemented yet.")
