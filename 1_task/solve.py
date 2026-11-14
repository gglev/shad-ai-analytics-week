from math import comb

def main():
    without_mirror = 13
    with_mirror = 3
    total = without_mirror + with_mirror
    alpha = 0.05

    tail_limit = min(without_mirror, with_mirror)
    tail_count = sum(comb(total, k) for k in range(tail_limit + 1))
    p_value = min(1.0, 2 * tail_count / 2**total)

    print(f"{p_value:.15f} {int(p_value <= alpha)}")


if __name__ == "__main__":
    main()
