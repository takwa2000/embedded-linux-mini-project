import time
import random

def read_temperature():
    return round(random.uniform(20.0, 30.0), 2)

if __name__ == "__main__":
    while True:
        temp = read_temperature()
        with open("sensor_data.txt", "w") as f:
            f.write(str(temp))
        print(f"Temperature written: {temp}")
        time.sleep(2)
