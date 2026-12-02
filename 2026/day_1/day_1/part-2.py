# That worked perfectly! The Elves quickly locate all the contraptions, apparatuses, and gizmos they need.

# While they're loaded onto the train, you go to help the Elves looking for the remaining three types of things they need: thingamabobs, thingamajigs, and screws. One of the Elves vaguely recalls her grandfather complaining about how he had to walk all the way across the shed every time he needed a thingamajig, thingamabob, or a screw, since there were always so few containers of each.

# Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?

from inputs import ids

def count_ids(ids:list[int], n:int) -> list[int]:
    count = {}

    for id in ids :
        count[id] = count.get(id, 0) + 1
        
    return [key for key, value in sorted(count.items(), key=lambda item : item[1])][:n]

most_common = count_ids(ids, 3)

product = 1
for elem in most_common :
    product *= elem

print(most_common)
print(product)