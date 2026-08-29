def solution(quiz):
    answer = []
    
    for q in quiz:
        tokens = q.split(" ")
        x = int(tokens[0])
        op = tokens[1]
        y = int(tokens[2])
        z = int(tokens[4])
    
        if op == "+":
            result = x + y
        elif op == "-":
            result = x - y
            
        if result == z:
            answer.append("O")
        else:
            answer.append("X")
    
    return answer