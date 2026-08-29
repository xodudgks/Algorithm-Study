def solution(babbling):
    ok = ["aya", "ye", "woo", "ma"]
    answer = 0
    
    for word in babbling:
        w = word
        for syl in ok:
            w = w.replace(syl, " ")   # ""가 아니라 " "로 치환
        
        if w.strip() == "":            # 공백 다 지우고 나서 빈 문자열이면
            answer += 1
    
    return answer