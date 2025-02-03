football = ["Arsenal", "Liverpool", "Manchester United", "Chelsea"]

print (football)

print (len (football))

football.append ("Tottenham")

print (football)

football.remove ("Chelsea")

print (football)

print ("Arsenal" in football)
print ("Aston Villa" not in football)

print (football [1])

football [1] = "Manchester City"
print (football)

print (football.index ("Arsenal"))

for i in range (0, len(football)):
    print (football [i])

for i in football:
    print (i)

