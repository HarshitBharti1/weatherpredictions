#the weather elements
weather = (1, 0, 0, 0, 1, 1, 0)

#two conditions of weather types
sunny = 0
rainy = 0

#predicting the main part, wheather if it'll be a sunny day or a rainy day
for i in range(0,7):
    if(weather[i]==0):
        rainy+=1
    else:
        sunny+=1

#if its gonna be a sunny day then good weather, if its gonna be a rainy day then its gonna be a bad weather
if(sunny>rainy):
    print("very very very good weather but dont get fried by the sun because a curved building can melt cars!!! upto 250 degrees!!!!! and it will melt you for sure!!!!")
else:
    print("very very very bad weather but dont get into the big tornado that is straight headed for your homes!!! it can lift you up and throw you at 843984322358259258209 MPH!!!!")