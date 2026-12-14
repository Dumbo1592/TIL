from itertools import permutations

def solution(k, dungeons):
    answer = []
    data = list(permutations(dungeons))

    for i, case in enumerate(data):
        init = k
        answer.append(0)
        for a, b in case:
            if init >= a:
                init-=b
                answer[i]+=1

    return max(answer)

print(solution(80, [[80,20],[50,40],[30,10]]))

