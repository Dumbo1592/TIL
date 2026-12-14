import sys
input = sys.stdin.readline

q = []
out = []
for _ in range(int(input())):
    cmd = input().split()
    match cmd[0]:
        case '1':
            q.append(cmd[1])
        case '2':
            out.append(q.pop() if q else '-1')
        case '3':
            out.append(str(len(q)))
        case '4':
            out.append('0' if q else '1')
        case '5':
            out.append(q[-1] if q else '-1')
print('\n'.join(out))
