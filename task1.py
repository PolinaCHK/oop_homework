class Cat:
	def __init__(self, cats_name, cats_age):
		self.cats_name = cats_name
		self.cats_age = cats_age

	def meow(self):
		return f"Мяу! Меня зовут {self.cats_name}"

	def happy_birthday(self):
		self.cats_age +=1
		return f"{self.cats_name} празднует день рождения - ему {self.cats_age}"

cat = Cat("Барсик", 3)
print(cat.meow())
print(cat.happy_birthday())
print(cat.cats_age)