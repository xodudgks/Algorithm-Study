def solution(A, B):
    now = A
    
    for i in range (len(A)):
        if now == B:
            return i
        now = now[-1] + now[:-1]
        
    return -1