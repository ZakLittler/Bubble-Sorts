#   Bubble Sort
#   Zak Littler
#   18/11/25, 20/11/25
#   OCR AS Computer Science

#

#   - Imports -

import random


#   - Constants -




#   - Global Variables -

example_list = [random.randint(0, 100) for x in range(100)]


#   - Sub-Programs -

def bubbleSort(plist):
    ammended = True
    n = len(plist) - 1
    
    while ammended and n > 0:
        ammended = False
        
        for i in range(n):
            
            if plist[i] > plist[i + 1]:
                plist[i], plist[i + 1] = plist[i + 1], plist[i]
                ammended = True

        n -= 1

    return plist

#   - Main Program -

try:
    print(bubbleSort(example_list))

except Exception as e:
    print("Error Occured", e)
