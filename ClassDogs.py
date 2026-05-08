class Dogs:
    species = "Animal"
    def __init__(self, name, age):
        self.name = name
        self.age = age
Chihuahua = Dogs("Chihuahua", 14)
Shih_Tzu = Dogs("Shih Tzu", 10)
Beagle = Dogs("Beagle", 12)

print("Chihuahua is a {}".format(Chihuahua.species))
print("Shih Tzu is also a {}".format(Shih_Tzu.species))
print("Beagle is also a {}".format(Beagle.species))

print("{} is {} years old".format(Chihuahua.name, Chihuahua.age))
print("{} is {} years old".format(Shih_Tzu.name, Shih_Tzu.age))
print("{} is {} years old".format(Beagle.name, Beagle.age))