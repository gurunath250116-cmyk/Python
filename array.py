import array as arr


numbers = arr.array('i', [10, 20, 30, 40, 50])


print("First element:", numbers[0])      
print("Last element:", numbers[-1])      


numbers.append(60)                       
numbers.insert(1, 15)                    
numbers.remove(30)                       
popped = numbers.pop()                   
print("Updated array:", numbers)
