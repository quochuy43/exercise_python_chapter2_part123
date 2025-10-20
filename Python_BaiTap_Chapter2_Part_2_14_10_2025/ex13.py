# exercise 13
lines = []
while True:
   s = input()
   if s.lower() == 'done':
      break
   else: 
      lines.append(s.upper())
for sentence in lines:
    print(sentence)
