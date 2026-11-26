# SCCM4910 lab project - four-operation calculator
def add(a, b):
	return a + b

def subtract(a, b):
	return a - b

def multiply(a, b):
	return a * b

def divide(a, b):
	return a / b

def CircleArea(r):
	if r>=0:
		return 3.14 * r * r
	else:
		return "NaN"
def test_circlearea():
	assert CircleArea(-4) == "Error"


def main():
	firstRun = True
	result = 0
	while True:
		if firstRun == True:
			num1 = float(input("Enter first number: "))
		else:
			option1 = input("Enter 'c' to clear memory, otherwise press enter to use previous result. : ")
			if option1 == "c":
				num1 = float(input("Enter first number: "))
				option1 = ""
		operator = input ("Enter operator (+, -, *, /) : ")
		num2 =  float(input("Enter second number: "))
		if operator == "+":
			result = add(num1,num2)
			falseOperator = False
		elif operator == "-":
			result = subtract(num1,num2)
			falseOperator = False
		elif operator == "*":
			result = multiply(num1,num2)
			falseOperator = False
		elif operator== "/":
			result = divide(num1,num2)
			falseOperator = False
		else:
			print("Unknown Operator", operator)
			falseOperator = True
		if falseOperator == False:
			print("Result: ", num1, operator, num2, "=", result)
			num1 = result
			firstRun = False
		else:
			print("Cannot output result due to unknown operator.")
if __name__ == "__main__":
	main()
