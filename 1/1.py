count = 0
line_correct = ""
dictionary = {}
frequency = 0
testing_for_highest = 0
highest1 = 0
highest1_id = 0
highest2 = 0
highest2_id = 0
highest3 = 0
highest3_id = 0

with open("input.txt", "r", encoding="utf-8") as f:
    full_input = f.readlines()
    for i in full_input:
        i = i.strip()
        if dictionary.get(i) == None:
            dictionary[i] = 1
        else:
            count = dictionary.get(i)
            new_count = count + 1
            dictionary[i] = new_count
    
    for i2 in full_input:
        i2 = i2.strip()
        testing_for_highest = dictionary.get(i2)
        if testing_for_highest > highest1:
            highest1 = testing_for_highest
            print(testing_for_highest)
            highest1_id = i2


    dictionary.pop(highest1_id)

    for i3 in dictionary:
            i3 = i3.strip()
            testing_for_highest = dictionary.get(i3)
            if testing_for_highest > highest2:
                highest2 = testing_for_highest
                print(testing_for_highest)
                highest2_id = i3

    dictionary.pop(highest2_id)

    for i4 in dictionary:
                i4 = i4.strip()
                testing_for_highest = dictionary.get(i4)
                if testing_for_highest > highest3:
                    highest3 = testing_for_highest
                    print(testing_for_highest)
                    highest3_id = i4

print(highest1, ":", highest1_id, "   ", highest2, ":", highest2_id,"   ", highest3, ":", highest3_id)
print(int(highest1_id) * int(highest2_id) * int(highest3_id))