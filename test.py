album_set1 = set(["Thriller", 'AC/DC', 'Back in Black'])
album_set2 = set([ "AC/DC", "Back in Black", "The Dark Side of the Moon"])
album_set3 = set(["Thriller", 'AC/DC'])
print(album_set1)
print(album_set2)

intersection = album_set1 & album_set2
print(intersection)

diff =album_set1.difference(album_set2)
print(diff)

uni=album_set1.union(album_set2)
print(uni)

print(set(album_set1).issuperset(album_set3))

print("/////////")

player_name="leo messi"
sport='soccer'
achievement=23

if(achievement>10):
    print(f"{player_name} plays {sport} and has {achievement} achievements.")

else:
    print(f"{player_name} doesnt have more than 10 achievements.")



squares=['pink','yellow','blue','green']
for i in range (0,4):
    squares[i]='white'

print(squares)

squares=['pink','yellow','blue','green']
for square in squares:
    squares='white'

print(squares)
