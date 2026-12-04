def ft_count_harvest_recursive(i=1, days=int(input("Days until harvest: "))):
    if days >= 1:
        print(f"Day {i}")
        ft_count_harvest_recursive(i + 1, days - 1)
    else:
        print("Harvest time!")
