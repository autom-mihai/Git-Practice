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





def main():
    print("running")

if __name__ == "__main__":
    main()


    



try:
    value = float("abc")              # this raises ValueError
except ValueError as err:             # catch the SPECIFIC error
    print(f"Bad value: {err}")
finally:
    print("always runs, error or not")

    




def scale(raw: int) -> float:
    if not 0 <= raw <= 27648:
        raise ValueError(f"raw value out of range: {raw}")
    return raw / 27648 * 6.0

print(scale(27648))   # 3.0




with open("notes.txt", "w") as f:     # "w" write, "r" read, "a" append
    f.write("first line\n")
# here the file is already closed

with open("notes.txt") as f:
    for line in f:
        print(line.strip())







import csv

# write
with open("log.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "temperature"])
    writer.writerow(["10:00:00", 23.5])

# read, each row as a dict by column name
with open("log.csv", newline="") as f:
    for row in csv.DictReader(f):
        temp = float(row["temperature"])   # CSV values are always text -> convert
        print(row["time"], temp)





import json

config = {"url": "opc.tcp://192.168.0.1:4840", "limits": {"Temperature": [0, 60]}}
with open("config.json", "w") as f:
    json.dump(config, f, indent=2)

with open("config.json") as f:
    config = json.load(f)              # back to a dict
print(config["limits"]["Temperature"])  # [0, 60]





#How a class works: attributes = data, methods = behaviour
class Motor:
    def __init__(self, name: str, max_speed: float):
        self.name = name              # attributes = the object's own data
        self.max_speed = max_speed
        self.running = False

    def start(self) -> None:          # methods = behaviour
        self.running = True

    def stop(self) -> None:
        self.running = False

    def __repr__(self) -> str:        # how it looks when printed
        return f"Motor({self.name}, running={self.running})"


p101 = Motor("P101", 1500)            # two objects, like two instance DBs
p102 = Motor("P102", 3000)
p101.start()
print(p101, p102)                     # Motor(P101, running=True) Motor(P102, running=False)





#inheritance: a subclass inherits attributes and methods from the parent class

class VfdMotor(Motor):                # a Motor with a speed setpoint
    def set_speed(self, speed: float) -> None:
        self.speed = min(speed, self.max_speed)

p101 = VfdMotor("P101", 1500)
p101.set_speed(2000)

print(p101.name, p101.speed)          # P101 1500  (speed limited to max_speed)





#Data Classes: a simple way to define a class with attributes and default values
from dataclasses import dataclass

@dataclass
class Measurement:
    tag: str
    value: float
    unit: str = "°C"

m = Measurement("TT101", 23.5)
print(m)   # Measurement(tag='TT101', value=23.5, unit='°C')







# FAKE PLC
class FakePlc:
    #Pretends to be a PLC, for unit tests.
    def __init__(self):
        self.values = {"Temperature": 25.0}

    def read(self, tag: str) -> float:
        return self.values[tag]

    def write(self, tag: str, value) -> None:
        self.values[tag] = value

print (FakePlc().read("Temperature"))  # 25.0







# file: tests/test_scaling.py
from Scaling import scale

def test_half_range_is_half_pressure():
    assert scale(13824, 0.0, 6.0) == 3.0

def test_zero_is_low_limit():
    assert scale(0, 0.0, 6.0) == 0.0


"""


import pytest
from Checks import check_limits

LIMITS = {"Temperature": (0.0, 60.0)}

@pytest.mark.parametrize("temp, expected", [
    (25.0, []),
    (60.0, []),               # exactly on the limit is OK
    (60.1, ["Temperature"]),
    (-1.0, ["Temperature"]),
])
def test_check_limits(temp, expected):
    assert check_limits({"Temperature": temp}, LIMITS) == expected
    print(f"Tested temp={temp}, expected={expected}")   

