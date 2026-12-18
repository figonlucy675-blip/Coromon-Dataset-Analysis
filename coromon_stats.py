"""
ITSC 1212 Project 4

"""


# --------------------------------------------------
# PROVIDED FUNCTION (DO NOT MODIFY)
# --------------------------------------------------
def load_coromon_data(filename: str) -> list:
    """
    Reads Coromon data from a CSV file and returns it as a nested list.
    Each inner list represents one Coromon.
    """
    data = []

    file = open(filename, 'r')

    # Skip header row
    file.readline()

    for line in file:
        values = line.strip().split(',')

        # Convert numeric values to integers (indices 2 -> end)
        for i in range(2, len(values)):
            values[i] = int(values[i])

        data.append(values)

    file.close()

    return data


# --------------------------------------------------
# QUICK EXPLORATION
# Uncomment the following lines to see what a single Coromon entry looks like
# --------------------------------------------------

coromon_data = load_coromon_data(r"C:\Comp Sci\Projects\Project 4\Coromon_Dataset.txt")  # changed the code in () because the file wasn't findable

# print(coromon_data[0])          # inspect the first Coromon entry
# print(type(coromon_data[0]))   # confirm the type of each element (should be a list)

# print(coromon_data[20])        # inspect another Coromon entry (21st)

# print(len(coromon_data))       # determine the total number of entries in the dataset



# --------------------------------------------------
# ADD YOUR CODE BELOW THIS LINE
# --------------------------------------------------

# Part A: 
import random
def display_random_coromon(coromon_data):
    """
    Selects one random Coromon from the dataset and displays
    its name, type, and numeric attributes.
    """
    print(f"Total number of coromon: {len(coromon_data)}") 
    print(" ")                  # empty str to create a gap in output
    random_coromon = random.choice(coromon_data)
    print(f"Randomly selected coromon: {random_coromon[0]}")  #name
    print(f"Type: {random_coromon[1]}")                       #type
    print(f"Health Points: {random_coromon[2]}")              #health points
    print(f"Attack: {random_coromon[3]}")                     #attack
    print(f"Special Attack: {random_coromon[4]}")             #special attack
    print(f"Defense: {random_coromon[5]}")                    #defense
    print(f"Special Defense: {random_coromon[6]}")            #special defense
    print(f"Speed: {random_coromon[7]}")                      #speed
    print(f"Stamina Points: {random_coromon[8]}")             #stamina points

    print("   ")                # empty str to create a gap in output
   
    print("Distinct Coromon Types:")
    seen = set()
    for sublist in coromon_data:
        if sublist[1] not in seen:
            print(sublist[1])
            seen.add(sublist[1])
display_random_coromon(coromon_data)


def organize_by_type(coromon_data):
    """
    Organizes Coromon data by type using lists (no dictionaries).

    Returns multiple parallel lists that store:
    - unique types
    - counts per type
    - totals per attribute per type
    """
    types = []  #stores name of coromon type
    counts = [] #stores how coromon of that type
    totals = [] #stores total values for numeric attributes of that type

    for coromon in coromon_data:
        coromon_type = coromon[1]
        if coromon_type not in types: 
            types.append(coromon_type)
            counts.append(1)
            totals.append([
                coromon[2],
                coromon[3],
                coromon[4],
                coromon[5],
                coromon[6],
                coromon[7],
                coromon[8]
            ])
        else:
            index = types.index(coromon_type)
            counts[index] +=1
            
            totals[index][0] += coromon[2]
            totals[index][1] += coromon[3]
            totals[index][2] += coromon[4]
            totals[index][3] += coromon[5]
            totals[index][4] += coromon[6]
            totals[index][5] += coromon[7]
            totals[index][6] += coromon[8]

            
    return(types, counts, totals)
print(organize_by_type(coromon_data))

def compute_type_averages(types, counts, totals):
    """
    Computes average stats for each type and returns
    a nested list of averages.
    """
    averages = []
     
    for i in range(len(types)):
        current_averages = []
        for j in range(6):
            current_averages.append(totals[i][j] / counts[i])
        averages.append(current_averages)
    return averages

def find_max_average(types, averages, attribute_index):
    """
    Computes average stats for each type and returns
    a nested list of averages.
    """

    max_value = averages[0][attribute_index]
    max_types = [types[0]]

    for i in range(1, len(types)):
        value = averages[i][attribute_index]
        if value > max_value:
            max_value = value
            max_types = [types[i]]
        elif value == max_value:
            max_types.append(types[i])
    return max_types

def find_min_average(types, averages, attribute_index):
    """
    Returns the type name(s) with the lowest average
    for the given attribute index.
    """
    min_value = averages[0][attribute_index]
    min_types = [types[0]]

    for i in range(1, len(types)):
        value = averages[i][attribute_index]
        if value < min_value:
            min_value = value
            min_types = [types[i]]
        elif value == min_value:
            min_types.append(types[i])
    return min_types

types, counts, totals = organize_by_type(coromon_data)
averages = compute_type_averages(types, counts, totals)

attributes = [
    "Health Points",
    "Attack",
    "Special Attack",
    "Defense",
    "Special Defense",
    "Speed"
]
for i in range(len(attributes)):
    highest = find_max_average(types, averages, i)
    lowest = find_min_average(types, averages, i)

    print(f"Highest average {attributes[i]}: {', '.join(highest)}")
    print(f"Lowest average {attributes[i]}: {', '.join(lowest)}")
    print()