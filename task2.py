from task2_exceptions import ImpossibleValue

class Rectangle:
	def __init__(self,a,b):
		self.a = a
		self.b = b
		if self.a <= 0 or self.b <=0 :
			raise ImpossibleValue(self.a,self.b)

	def area(self):
		return self.a*self.b

	def perimeter(self):
		return (self.a+self.b)*2

	def scale(self, factor):
		if factor <= 0:
			raise ValueError
		self.a = self.a*factor
		self.b = self.b*factor

	def __str__(self):
		 return f"Прямоугольник {self.a}×{self.b}"



		 