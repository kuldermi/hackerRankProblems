import random
# the number of rooms will appear equals to the number of members per group 
# e.g. if 3 members are present in a  group for there wil be 3 times room number will appear
# except captain's room 
# one room per group 
userInputGroup= int(input("Enter the size of the group:  ") )
roomNumberLists = []
roomNumberLists = input("Enter the unordered elements of the room number lists. : ")
roomNumberLists = [int(x) for x in roomNumberLists.split()]
numberOfRooms = len(roomNumberLists)
print()
# search the list and find out which number don't repeat

for room in roomNumberLists:
    if roomNumberLists.count(room) == 1:
        print(f"Captain's room:{room}")
 

