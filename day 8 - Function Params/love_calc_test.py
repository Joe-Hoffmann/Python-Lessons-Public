def calculate_love_score(name1, name2):
    test1 = "TRUE"
    test2 = "LOVE"
    sumoccurs1 = 0
    sumoccurs2 = 0
    names = name1.upper() + name2.upper()
    for letter in test1:
        occurs1 = names.count(letter)
        #print(letter + " occurs " +str(occurs1)+ " time(s)")
        sumoccurs1 += names.count(letter)
    #print("Total = " +str(sumoccurs1))
    for letter in test2:
        occurs2 = names.count(letter)
        #print(letter + " occurs " +str(occurs2)+ " time(s)")
        sumoccurs2 +=names.count(letter)
    #print("Total = " +str(sumoccurs2))
    love_score = str(sumoccurs1) + str(sumoccurs2)
    print(love_score)


calculate_love_score("Kanye West", "Kim Kardashian")