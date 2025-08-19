try:
    num1 = int(input("netr the first number: "))
    num2 = int(input("enetr the second number: "))
    result = num1/num2
print("result is :"result)
print("result is :",result1)
except ZeroDivisionError:
    print("ERROR CANT DIVIDE BY ZERO")
except ValueError:
    print("please enter neumerical value")
except Exception as ex:
    print("teh exception is:"ex)
except:
print("some eroor occured")
finally:
    print("i will execute no matter")