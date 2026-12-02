from inputs import ids

def count_elements(elements:list[int], n:int, reverse=False) -> list[int]:
    count = {}

    for id in elements :
        count[id] = count.get(id, 0) + 1
        
    return [key for key, value in sorted(count.items(), key=lambda item : item[1], reverse=reverse)][:n]

def product(elements:list[int]) -> int :
    product = 1
    for elem in elements :
        product *= elem
    return product


most_common = count_elements(elements=ids, n=3, reverse=True)
least_common = count_elements(elements=ids, n=3, reverse=False)

first_part = product(most_common)
second_part = product(least_common)

print(first_part)
print(second_part)