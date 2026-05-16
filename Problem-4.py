def sum_pair(num,target):
    
    for i in num:
        for j in num:
            if(i+j==target):
                print(i,j)
            

sum_pair([1,2,3,4,5],5)