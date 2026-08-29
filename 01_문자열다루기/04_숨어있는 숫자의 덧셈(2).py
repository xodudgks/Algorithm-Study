def solution(my_string):
    answer = 0
    temp = ""
    
    for t in my_string:
        if t.isdigit():
            temp = temp + t
        else:
            if temp != "":
                answer = answer + int(temp)
                temp = ""
    if temp != "":
        answer = answer + int(temp)
    
    return answer