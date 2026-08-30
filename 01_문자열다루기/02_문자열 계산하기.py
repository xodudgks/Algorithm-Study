def solution(my_string):
    tokens = my_string.split(" ")
    answer = int(tokens[0])
    
    i = 1
    while i < len(tokens):
        op = tokens[i]           # 홀수 인덱스: 연산자
        num = int(tokens[i + 1])  # 그 다음 칸: 숫자
        
        if op == "+":
            answer += num
        elif op == "-":
            answer -= num
        
        i += 2   # 2칸씩 건너뛰기
    
    return answer