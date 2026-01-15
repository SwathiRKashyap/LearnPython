Age= int(input('What is your age?\n'))

decades =Age/10

print('You are'+ " "+ str(decades)+" " +' decades old')

print('or')

Age= int(input('What is your age?\n'))
decades =Age //10
Years= Age %10

print('You are '+str(decades)+ ' decades and '+str(Years)+ ' Years Old' )