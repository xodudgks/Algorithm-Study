def solution(babbling):
    ok = ["aya", "ye", "woo", "ma"]
    answer = 0
    
    for word in babbling:
        w = word
        
        for syl in ok:
            w = w.replace(syl + syl, "#")
            
        for syl in ok:
            w = w.replace(syl, " ")
            
        if w.strip() == "":
            answer += 1 
        
    return answer