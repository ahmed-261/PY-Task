import itertools
def main():
    import sys
    data = sys.stdin.read().split()
    if not data:
        return
    K = int(data[0])
    M = int(data[1])
    lists = []
    index = 2
    for i in range(K):
        n = int(data[index])
        index += 1
        arr = list(map(int, data[index:index+n]))
        index += n
        sq_mod_list = [(x * x) % M for x in arr]
        lists.append(sq_mod_list)
    max_val = 0
    for combination in itertools.product(*lists):
        total = sum(combination) % M
        if total > max_val:
            max_val = total
    print(max_val)
if __name__ == '__main__':
    main()