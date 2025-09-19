import numpy as np

temps = np.array([
    [30, 32, 31, 29, 28, 27, 26],   # City A
    [22, 21, 23, 24, 25, 56, 24],   # City B
    [15, 17, 46, 18, 19, 20, 21]    # City C
])

city_a = np.max(temps[0])
print(city_a)

highest_temp_in_all_cities = np.max(temps)
print(highest_temp_in_all_cities)


for day in range(temps.shape[1]):   
    print(f"Day {day+1} max:", np.max(temps[:, day]))

city_a_average = np.mean(temps[0])
print(city_a_average)

city_b_average = np.mean(temps[1])
print(city_b_average)


if city_a_average >= city_b_average:
   print("highest hot temperature is in city a" , city_a_average)
else:
   print("highest hot temperature is in city b" , city_b_average)
