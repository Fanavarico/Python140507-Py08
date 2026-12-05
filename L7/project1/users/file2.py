def is_valid_password(password):
	if len(password)<8:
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