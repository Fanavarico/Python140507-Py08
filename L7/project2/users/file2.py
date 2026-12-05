from file1 import add

def is_valid_password(password):
	if len(password)<8:
		c= add(10,20)
		return False 
	elif password.isdigit():
		return False
	elif password.isalpha():
		return False
	elif password.isupper():
		return False
	elif password.islower():
		return False
	else:
		return True