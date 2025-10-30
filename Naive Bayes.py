import csv 
weather_data=[row for row in csv.reader(open('weather.csv'))]
weather_data=weather_data[1:]
yes_data=[row for row in weather_data if row[-1]=="Yes"]
no_data=[row for row in weather_data if row[-1]=="No"]

def prob(index, parameter,subset):
    count=0
    for row in subset:
        if row[index]==parameter:
            count+=1
    return count/len(subset)

def predict(outlook,temperature,humidity,wind):
    total_yes=len(yes_data)/len(weather_data)
    total_no=len(no_data)/len(weather_data)

    yes_chance=prob(0,outlook,yes_data)*prob(1,temperature,yes_data)*prob(2,humidity,yes_data)*prob(3,wind,yes_data)*total_yes
    no_chance=prob(0,outlook,no_data)*prob(1,temperature,no_data)*prob(2,humidity,no_data)*prob(3,wind,no_data)*total_yes
    if yes_chance>no_chance:
        return "Yes"
    else:
        return "No"
test=["Sunny","Cool","Normal","Weak"]
print(predict(*test))