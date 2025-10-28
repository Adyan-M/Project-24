def power_set(my_set):
    n = len(my_set)
    power_set_size = 1 << n

    print("Power Set:")
    power_set = []
    for counter in range(power_set_size):
        subset = []
        for j in range(n):
            if counter & (1 << j):
                subset.append(my_set[j])
        power_set.append(subset)
    return power_set
my_set = "AnythingThatsGibberish"
print(power_set(my_set))