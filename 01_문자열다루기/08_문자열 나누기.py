def solution(s):
    answer = 0
    
    while len(s) > 0:
        x = s[0]
        count_x = 0
        count_diff = 0
        i = 0
        
        while True:
            if s[i] == x:
                count_x += 1
            else:
                count_diff += 1
            i += 1
            
            if count_x == count_diff:
                break
            if i == len(s):
                break
        answer += 1
        s = s[i:]
    
    
    return answer