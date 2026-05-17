'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
import numpy as np

arr = np.array([2,3,4,5,6,7,8,9])
arr = arr.reshape(2,-1)
print(arr)

matriz = np.array([[1,2,3,4],[2,3,4,5],[5,6,7,8]])

print( matriz[ 1, 1 ] )
print( matriz[ 0, : ] )
print( matriz[ :, 0 ] )



fla_matriz = matriz.flatten();

print( fla_matriz.max() )

mascara = matriz > 3
print(matriz[mascara])

print( np.sqrt(fla_matriz) )
total = matriz.sum();

print(total)