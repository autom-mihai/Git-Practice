"""
name = "Mihai"
print(f"Hello, {name}! Python works.")

temperature = 23.5        # float  (like REAL)
count = 10                # int    (like DINT, but no size limit)
pump_on = True            # bool   (True/False with capital letters)
name = "Pump_P101"        # str    (text)
nothing = None            # None   ("no value")

print(type(temperature))  # <class 'float'>
value = int("42")         # convert text -> int
text = str(3.14)          # convert number -> text


tag = "Pump_P101"
print(tag.upper())            # PUMP_P101
print(tag.split("_"))         # ['Pump', 'P101']
print(tag.startswith("Pump")) # True

temp = 63.456
print(f"{tag}: {temp:.1f} °C")  # Pump_P101: 63.5 °C   <- f-string, use it everywhere

if temp > 60:
    print("ALARM: too hot")
elif temp > 50:
    print("Warning")
else:
    print("OK")




# for: go through a sequence
for i in range(3):            # 0, 1, 2
    print(i)

for tag in ["P101", "P102"]:  # go through a list
    print(tag)

# while: repeat while a condition is true
retries = 0
while retries < 3:
    retries += 1

# break = leave the loop, continue = skip to the next round
for value in [10, -1, 20]:
    if value < 0:
        continue
    print(value)




#LIST
temps = [21.5, 22.0, 64.3]
temps.append(23.1)        # add at the end
print(temps[0])           # 21.5  (index starts at 0, like ARRAY[0..n])
print(temps[-1])          # 23.1  (last element)
print(temps[1:3])         # [22.0, 64.3]  (slice)
print(len(temps), max(temps), sum(temps) / len(temps))




#DICTIONARY
signals = {"Temperature": 23.5, "Pressure": 2.1}
print(signals["Temperature"])         # 23.5
signals["Flow"] = 12.0                # add or change
print(signals.get("Level", 0.0))      # 0.0 -> .get gives a default instead of a KeyError

for name, value in signals.items():   # loop over keys and values
    print(f"{name} = {value}")



#Tuple and unpacking
limit = (0.0, 60.0)
low, high = limit         # "unpacking": two variables from one tuple
print(f"low = {low}, high = {high}")



#comprehensions
temps = [21.5, 64.3, 22.0, 70.1]
too_hot = [t for t in temps if t > 60]        # [64.3, 70.1]
in_kelvin = [t + 273.15 for t in temps]
status = {tag: False for tag in ["P101", "P102"]}  # dict comprehension
print(status)



def scale(raw: int, low: float, high: float) -> float:
    #Convert a raw analog value 0..27648 to engineering units.
    return low + raw / 27648 * (high - low)

pressure = scale(13824, 0.0, 6.0)   # 3.0
print(f"Pressure: {pressure} bar")




def min_max(values: list[float]) -> tuple[float, float]:
    media=sum(values) / len(values)
    return min(values), max(values), media

low, high, media = min_max([21.5, 64.3, 22.0])
print(f"low = {low}, high = {high}, media = {media}")



import time                          # standard library
from datetime import datetime
from Checks import check_limits      # your own file checks.py

print(datetime.now())
time.sleep(1)                        # wait 1 second
print(check_limits(42))             # True
print(check_limits(150))            # False



"""

def main():
    print("running")

if __name__ == "__main__":
    main()
    