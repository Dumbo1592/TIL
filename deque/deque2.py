from collections import deque
import sys

def main():
    input = sys.stdin.readline
    test_case = int(input())
    dq = deque()
    for _ in range(test_case):
        n = input().split()
        match n[0]:
            case '1':
                dq.appendleft(n[1])
            case '2':
                dq.append(n[1])
            case '3':
                print(dq.popleft() if dq else -1)
            case '4':
                print(dq.pop() if dq else -1)
            case '5':
                print(len(dq))
            case '6':
                if dq:
                    print(0)
                else:
                    print(1)
            case '7':
                if dq:
                    print(dq[0])
                else:
                    print(-1) 
            case '8':
                if dq:
                    print(dq[-1])
                else:
                    print(-1)
if __name__ == "__main__":
    main()