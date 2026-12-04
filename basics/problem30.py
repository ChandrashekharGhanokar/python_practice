population=10000

for year in range(9,0,-1):
    population-=population*0.1
    print("The population after",year,"years is:",population)
