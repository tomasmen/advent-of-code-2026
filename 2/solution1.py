with open("input.txt", "r") as file:
    program = file.read().strip()
    # program = "roygbv"
    # program = "vbgyor"
    # program = "vvvvvv"

    # roygbv roygbv
    #
    # 012345 012345
    #
    #
    current_position = 0
    travelled_distance = 0

    mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    for letter in program:
        next_index = mapping[letter]
        difference = (next_index - current_position) % 6

        distance = 6 if difference == 0 else difference
        current_position = next_index
        travelled_distance += distance

        print(
            f"TD: {travelled_distance}, NI: {next_index} L: {letter}, DIST: {distance}"
        )
