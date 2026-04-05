# This is a file that was used to test functions and small bits of python code

import copy

def main():
  list = [('a',5),('a',1), (1,3)]
  list2 = [1,2]
  dictionary = {('a','b'): 1, ('a','c'): 2, ('a','d'): 3}

  for x in list2:
     for y in list2:
        print(f"{x} {y}")


if __name__ == "__main__":
    main()