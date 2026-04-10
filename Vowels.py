words='''
      Beautiful is better than ugly.
      Explicit is better then implicit.
      Simple is better than complex.
      complex is better than complicated.
#       '''
for vowels in words:
   if vowels not in 'aeiou':
        print(vowels,end='')