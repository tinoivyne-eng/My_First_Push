# Remove by variable[:number]

# names=["Ronaldo","Messi","Neymar"]
# print(names)
# names.append("Dybala")
# names.append("Yamal")
# names.append("Mbappe")
# print(names)
# names=names[:4]
# # names.remove(names[3])
# # names.remove(names[2])
# print(names)

# for name in names:
#     print(f"You are the goat {name}")


# Remove by variable.remove(name)


# names=["Ronaldo","Messi","Neymar"]
# print(names)
# names.append("Dybala")
# names.append("Yamal")
# names.append("Mbappe")
# print(names)
# for name in ["Dybala","Yamal","Mbappe"]:
#     names.remove(name)

# for name in names:
#     print(f"You are the goat {name}")


# Remove with remove_list

# names=["Ronaldo","Messi","Neymar"]
# print(names)
# names.append("Dybala")
# names.append("Yamal")
# names.append("Mbappe")
# print(names)
# remove_list = ["Mbappe", "Yamal", "Dybala"]
# names = [name for name in names if name not in remove_list]

# print(names)

# for name in names:
#     print(f"You are the goat {name}")


# Remove by del

# names=["Ronaldo","Messi","Neymar"]
# print(names)
# names.append("Dybala")
# names.append("Yamal")
# names.append("Mbappe")
# print(names)
# del names[3:]   # removes from index 2 to the end

# print(names)

# for name in names:
#     print(f"You are the goat {name}")

# Remove by slicing and from where the number starts to the end


# names = ["Ronaldo", "Messi", "Neymar", "Dybala", "Yamal", "Mbappe"]

# print(names[1:4])