import re
def main():
    n, m = map(int, input().split())
    matrix = []
    for _ in range(n):
        line = input()
        padded_line = (line + ' ' * m)[:m]
        matrix.append(padded_line)
    s = ''.join(matrix[i][j] for j in range(m) for i in range(n))
    pattern = r'(?<=[a-zA-Z0-9])[^a-zA-Z0-9]+(?=[a-zA-Z0-9])'
    cleaned_s = re.sub(pattern, ' ', s)
    print(cleaned_s)
if _name_ == '_main_':
    main()