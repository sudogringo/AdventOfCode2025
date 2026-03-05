print(
    sum(
        [
            (
                num
                if any(
                    (
                        all(
                            all(chunk[0] == letter for letter in chunk)
                            for chunk in [str(num)[ii::i] for ii in range(i)]
                        )
                        if len(str(num)) % i == 0
                        else False
                    )
                    for i in range(1, len(str(num)) // 2 + 1)
                )
                else 0
            )
            for rnge in open("puzzle_input.txt").readline().split(",")
            for num in range(
                *map(lambda x: x[0] + int(x[1]), enumerate(rnge.split("-")))
            )
        ]
    )
)
