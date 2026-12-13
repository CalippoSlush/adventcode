with open('input.txt', 'r') as file:
    text = file.read()
def combination(buttons, n):
    if n == 0:
        return [[]]
    if not buttons:
        return []
    first = buttons[0]
    rest = buttons[1:]
    with_first = []
    for combo in combination(rest, n - 1):
        with_first.append([first] + combo)
    without_first = combination(rest, n)
    return with_first + without_first
def combination_with_repeat(buttons, n):
    if n == 0:
        return [[]]
    if not buttons:
        return []
    first = buttons[0]
    rest = buttons[1:]
    with_first = []
    for combo in combination_with_repeat(buttons, n - 1):
        with_first.append([first] + combo)
    without_first = combination_with_repeat(rest, n)
    return with_first + without_first
def part1(input_data):
    lines = [l for l in input_data.split("\n") if l.strip()]
    total_presses = 0
    for line in lines:
        parts = line.split()
        target_str = parts[0].strip("[]")
        target_state = [1 if c == '#' else 0 for c in target_str]
        buttons_data = []
        raw_buttons = parts[1:-1]
        for btn_str in raw_buttons:
            clean_str = btn_str.replace("(", "").replace(")", "")
            indices = [int(x) for x in clean_str.split(",")]
            buttons_data.append(indices)

        found_for_machine = False
        for n in range(len(buttons_data) + 1):
            for combo in combination(buttons_data, n):
                current_state = [0] * len(target_state)
                for btn_indices in combo:
                    for index in btn_indices:
                        current_state[index] = 1 - current_state[index]

                if current_state == target_state:
                    total_presses += n
                    found_for_machine = True
                    break

            if found_for_machine:
                break

    return total_presses
def part2(input_data):
    lines = [l for l in input_data.split("\n") if l.strip()]
    total_presses = 0
    for line in lines:
        parts = line.split()
        buttons_data = []
        raw_buttons = parts[1:-1]
        for btn_str in raw_buttons:
            clean_str = btn_str.replace("(", "").replace(")", "")
            indices = [int(x) for x in clean_str.split(",")]
            buttons_data.append(indices)
        clean_str = parts[-1].replace("{", "").replace("}", "")
        joltage_amount = [int(x) for x in clean_str.split(",")]
        found_for_machine = False
        print("Checking line:", line)
        min_j = min(joltage_amount)
        max_j = sum(joltage_amount)
        for n in range(min_j,max_j+1):
            for combo in combination_with_repeat(buttons_data, n):
                current_joltage = [0] * len(joltage_amount)
                for btn_indices in combo:
                    for index in btn_indices:
                        current_joltage[index] +=1
                        flag_surpass = False
                        for i in range(len(current_joltage)):
                            if current_joltage[i] > joltage_amount[i]:
                                flag_surpass = True
                                break
                        if flag_surpass:
                            break
                if current_joltage == joltage_amount:
                    total_presses += n
                    found_for_machine = True
                    break

            if found_for_machine:
                print("Found machine with joltage amount:", n)
                break

    return total_presses
print(part1(text))
print(part2(text))