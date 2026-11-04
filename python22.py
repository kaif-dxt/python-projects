gdp=float(input("Enter the gdp of the country:"))
x=float(input("Enter the amount of income by expatriates:"))
m=float(input("Enter the amount of income by foreign entities:"))
population=int(input("Enter the total current populaton:"))
gni=gdp+x-m
pci=(gni*1000000000)/population
print("----------MACROECONOMIC REPORT----------")
if pci> 13845:
    print("The country is of high income according to World Bank 2023")
elif pci>=1400:
    print("The country is of middle income according to World Bank 2023")
else:
    print("The country is of low income according to World Bank 2023")
print(f"The per capita of the country in the current fiscal year is ${pci:.2f}")
print(f"The gross national income in the current fiscal year is {gni:2f}")
print("Econ AI report terminated.")