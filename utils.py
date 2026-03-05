def fact(n):
	if n == 0 :
		return 1
	elif n < 0 :
		return None
	elif n > 0 :
		for x in range(1, n):
			n *= x
		return n

import math

def roots(a, b, c):
	"""Computes the roots of the ax^2 + bx + x = 0 polynomial.
	
	Pre: -
	Post: Returns a tuple with zero, one or two elements corresponding
		to the roots of the ax^2 + bx + c polynomial.
	"""
	discriminant = b**2 - 4*a*c

	if discriminant < 0 :
		return ()
	
	elif discriminant == 0:
		root = -b/(2*a)
		return (root,)
	
	else : 
		sqrt_d = math.sqrt(discriminant)
		root1 = (-b - sqrt_d) / (2*a)
		root2 = (-b + sqrt_d) / (2*a)
		return (root1, root2)
 
from scipy.integrate import quad

def integrate(function, lower, upper):
	"""Approximates the integral of a fonction between two bounds
	
	Pre: 'function' is a valid Python expression with x as a variable,
		'lower' <= 'upper',
		'function' continuous and integrable between 'lower‘ and 'upper'.
	Post: Returns an approximation of the integral from 'lower' to 'upper'
		of the specified 'function'.

	Hint: You can use the 'integrate' function of the module 'scipy' and
		you'll probably need the 'eval' function to evaluate the function
		to integrate given as a string.
	"""
	def f(x):
		return eval(function)
	result, _ = quad(f, lower, upper)
	return result

if __name__ == '__main__':
	print(fact(5))
	print(roots(1, 0, 1))
	print(integrate('x ** 2 - 1', -1, 1))
