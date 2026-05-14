message = 'HI i am generative A.I'

print('total length of message is :', len(message))


#operator with string
#print("*" * 100)
#print(message * 10, end='.')

print(message.upper())
print(message.title())

new_message = '  python  '
print(new_message)
print(new_message.lstrip())
print(new_message.rstrip())
print(new_message.strip())


update_message = new_message.replace(new_message, 'DJango')
print('Updated message is here',update_message)
print(message.count('a'))
print(message.find('a'))
print(new_message[2])

# input("Enter your hobby ")
# print("Thank you")

#type casting 
number = input("Enter a number ")
print(type(number))
number = float(number)
print(type(number))




