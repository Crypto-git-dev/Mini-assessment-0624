def solve(n, events):
    water = 0
    last_time = 0

    for t, v in events:
        # leak between last event and current
        dt = t - last_time
        water = max(0, water - dt)

        # refill
        water += v

        last_time = t

    return water


def main():
    # ===== Mock Test Cases =====

    tests = [
        (4, [(1, 3), (3, 1), (4, 4), (7, 1)]),
        (3, [(1, 8), (10, 11), (21, 5)]),
        (10, [
            (2, 1), (22, 10), (26, 17), (29, 2), (45, 20),
            (47, 32), (72, 12), (75, 1), (81, 31), (97, 7)
        ])
    ]

    for i, (n, events) in enumerate(tests, 1):
        print(f"Test {i}:", solve(n, events))


if __name__ == "__main__":
    main()