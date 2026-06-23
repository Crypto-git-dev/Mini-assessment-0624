def maximize_a(A, B):
    # count digits in B
    freq = [0] * 10
    for c in B:
        freq[int(c)] += 1

    res = []

    for ch in A:
        a = int(ch)

        best = a

        # try best digit from 9 → 0
        for d in range(9, -1, -1):
            if freq[d] > 0 and d > a:
                best = d
                freq[d] -= 1
                break

        res.append(str(best))

    return "".join(res)


def main():
    # ===== Mock Test Cases =====

    tests = [
        ("5123", "987"),
        ("1000", "9876"),
        ("12345", "54321"),
        ("999", "123"),
        ("13579", "24680"),
    ]

    for i, (A, B) in enumerate(tests, 1):
        print(f"Test {i}:", maximize_a(A, B))


if __name__ == "__main__":
    main()