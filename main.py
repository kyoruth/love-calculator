def calculate_love_score(name1 , name2):
    
   combo = (name1 + name2).lower()
   
   true_letters = "true"
   love_letters = "love"
        
   true_total = 0
   love_total = 0
   
   for char in true_letters:
       count = 0
       for letters in combo:
           if letters == char:
               count += 1
       print(char.upper(), "occurs",count,"times" )
       true_total += count
   print("\ntotal : ", true_total)
       
       
   for char in love_letters:
        count = 0
        for letters in combo:
            if letters == char:
                count += 1
        print(char.upper(),"occurs",count,"times")
        love_total += count
   print("\ntotal :",love_total)

   love_score = int(str(true_total) + str(love_total))
   print("\nlove_score =",love_score)
   
   
man_name = input("enter the man name : ")
woman_name = input("enter the woman name : ")
        
calculate_love_score(man_name,woman_name)