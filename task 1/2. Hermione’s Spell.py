spell = (input())
spell = spell.upper()

lumos = set(['L','U','M','O','S'])
found = set()
count =0
for i in spell:
    count+=1
    if i in lumos:
       found.add(i)
    if found == lumos:
        print(count)
        break
else :
    print("-1")
    
        
   
