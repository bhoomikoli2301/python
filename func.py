def count():
  number = 0
  new = 0
  with open("story.txt", "r") as file:
     for line in file:
        number += 1
        if not line.startswith("T"):
           new += 1
  print("the number of lines:", number)
  print("lines without of T letter:", new)
count()
