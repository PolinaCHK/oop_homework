class Point:
	def __init__(self, x, y):
		self.x = x
		self.y = y

	def __str__(self):
		return f"Point({self.x}, {self.y})"
		
	def move(self, dx, dy):
		self.x += dx
		self.y += dy


class Line:
	def __init__(self, point1, point2):
		self.point1 = point1
		self.point2 = point2

	def __str__(self):
		return f"Line({self.point1}, {self.point2})"
	def length(self):
		return ((self.point1.x - self.point2.x)**2 + (self.point1.y - self.point2.y)**2)**0.5

	def move(self,dx,dy):
		self.point1.move(dx,dy)
		self.point2.move(dx,dy)
		



