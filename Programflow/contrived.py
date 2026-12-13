numbers= (8,16,24,32)
# In a (for-else) loop the else block excutes only if the loop completes without encountring a break
for number in numbers:
    if number % 8 != 0:
        #reject the list 
        print ("numbers are unaccpectable")
        break

else :
    print("ALL the numbers are fine")