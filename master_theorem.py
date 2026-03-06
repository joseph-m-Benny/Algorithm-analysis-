import math 
 
def master_theorem(a, b, k): 
    log_val = math.log(a, b) 
    result = "" 
 
    if log_val > k: 
        case = "Case 1" 
        complexity = f"Theta(n^{round(log_val,2)})" 
    elif log_val == k: 
        case = "Case 2" 
        complexity = f"Theta(n^{k} log n)" 
    else: 
        case = "Case 3" 
        complexity = f"Theta(n^{k})" 
 
    result += f"a = {a}\n" 
    result += f"b = {b}\n" 
    result += f"f(n) = n^{k}\n" 
    result += f"log_b(a) = {round(log_val,2)}\n" 
    result += f"Master Theorem Case: {case}\n" 
    result += f"Final Complexity: {complexity}\n" 
 
    with open("master_theorem_output.txt", "w") as f: 
        f.write(result) 
 
    print(result) 
 
a = int(input("Enter a: ")) 
b = int(input("Enter b: ")) 
k = int(input("Enter power of n in f(n) (for n^k): ")) 
 
master_theorem(a, b, k)
