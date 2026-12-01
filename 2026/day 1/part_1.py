# Unfortunately, although there was clearly a careful inventory management system at work here once, those records seem to have been lost, and so nobody remembers what each ID actually means.

# You approach a group of Elves searching for the contraptions, gizmos, and apparatuses. They have had no luck searching through the hundreds of crates, but one of the Elves seems to recall that they used to have a lot of apparatuses and gizmos and contraptions.

# Maybe there's a faster way to find what they're looking for: identify the three most common IDs in the list. 

# Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?

from inputs import ids

def count_ids(ids:list[int], n:int) -> list[int]:
    count = {}

    for id in ids :
        count[id] = count.get(id, 0) + 1
        
    return [key for key, value in sorted(count.items(), key=lambda item : item[1], reverse=True)][:n]

most_common = count_ids(ids, 3)

product = 1
for elem in most_common :
    product *= elem

print(most_common)
print(product)