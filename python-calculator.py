print("Calculator")
print("Addition = 1 \n Subtraction : 2 \n Multiplication : 3 \n Division : 4")
calculation = input()  
if int(calculation) > 4  or int(calculation) < 1:
    print("ERROR")
else:
    print("enter value for a")
    value_a = input()
    print("enter value for b")
    value_b = input()
    if int(calculation) == 1: 
        def addition(a,b):
            return a+b
        result = addition(int(value_a),  int(value_b))
        print(result)
    elif int(calculation) == 2:
            def subrtaction(a,b):
                return a - b
            result = subrtaction(int(value_a),int(value_b))
            print(result)
            
    elif int(calculation) == 3 :
            def multiplication(a,b):
                return a * b
            result = multiplication(int(value_a),  int(value_b))
            print(result)
    elif int(calculation) == 4:
        def division(a,b):
            return a / b
        result = division(int(value_a),  int(value_b))
        print(result)
