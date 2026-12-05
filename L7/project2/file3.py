#from file1 import add
#from file1 import diff

from file1 import add,diff

def calculator(numb1,numb2,operation):
	if operation=='jam':
		result = add(numb1,numb2)
		return result

	elif operation=='tafrigh':
		result = diff(numb1,numb2)
		return result

	else:
		print('not found')
		return None