def ft_count_harvest_iterative():
    days = int(input("Days until harvest: "))
    x = range(1, days + 1)
    for day in x:
        print(f"Day {day}")
    print("Harvest time!")
