#   Bubble Sort
#   Zak Littler
#   18/11/25
#   OCR AS Computer Science

#

#   - Imports -




#   - Constants -




#   - Global Variables -

example_list = [2,6,4,1,3,5,9,8,7]


#   - Sub-Programs -

def bubbleSort(plist):
    ammended = True
    
    while ammended:
        ammended = False
        for i in range(len(plist) - 1):
            if plist[i] > plist[i + 1]:
                temp = plist[i]
                plist[i] = plist[i + 1]
                plist[i + 1] = temp
                ammended = True

    return plist

#   - Main Program -

try:
    print(bubbleSort(example_list))

except Exception as e:
    print("Error Occured", e)
