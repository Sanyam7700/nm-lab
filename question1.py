import math
import matplotlib.pyplot as plt
value_x=[]
value_y=[]

def gauss(a1,b1,c1,a2,b2,c2,x_initial,y_initial,max_iterations=100,tolerance=1e-6):
    x=x_initial
    y=y_initial

    for i in range (max_iterations):
        x_old=x
        y_old=y

        x=(c1-b1*y_old)/a1
        y=(c2-a2*x_old)/b2
        value_x.append(x_old)
        value_y.append(y_old)

        error_x=abs(x-x_old)
        error_y=abs(y-y_old)
        
        if error_x<tolerance and error_y<tolerance:
            print(f"\nConvergence reached after {i+1} iterations ")
            return x,y
        
    print("\nMaximum iterations have reached")
    return x,y

a1,b1,c1=3,1,8
a2,b2,c2=1,1,4

x_initial=0
y_initial=0


x,y=gauss(a1,b1,c1,a2,b2,c2,x_initial,y_initial)
print(f"x={x} and y={y}")
plt.plot(value_x,value_y)
plt.xlabel("Values of x")
plt.ylabel("Values of y")
plt.show()

plt.plot(value_x,label="X")
plt.plot(value_y,label="Y")
plt.xlabel("Iterations")
plt.ylabel("Values")
plt.show()
