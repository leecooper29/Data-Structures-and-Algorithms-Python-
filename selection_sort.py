def selection_sort(a_list):
    for fill_slot in range(len(a_list)-1,0,-1):
        pos_of_max=0
        for location in range(1,fill_slot+1):
            if a_list[location]>a_list[pos_of_max]:
                pos_of_max=location
        tmp=a_list[fill_slot]
        a_list[fill_slot]=a_list[pos_of_max]
        a_list[pos_of_max]=tmp

A=[3,4,-1,6]
print(A)
selection_sort(A)
print(A)
