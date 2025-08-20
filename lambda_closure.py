def compute_lambda_closure(nfa, states):
    closure = set(states)
    stack = list(states)

    while len(stack) > 0:
        current_state = stack.pop()

        if current_state in nfa and "λ" in nfa[current_state]:
            for i in nfa[current_state]["λ"]:
                if i not in closure:
                    closure.add(i)
                    stack.append(i)

    return closure


def transition(nfa, current_states, symbol):
    new_states = set()

    for state in current_states:
        if state in nfa and symbol in nfa[state]:
            new_states.update(nfa[state][symbol])

    return new_states


nfa = {
    "q0": {"λ": {"p", "t"}},
    "p": {"b": {"r"}, "a": {"p"}},
    "r": {"a": {"s"}},
    "s": {"b": {"s"}, "λ": {"w"}},
    "w": {"λ": {"q0"}},
    "t": {"b": {"t"}, "a": {"u"}},
    "v": {"a": {"v"}, "λ": {"w"}},
    "u": {"b": {"v"}},
}

start_state = "q0"
input_string = ""

current_states = compute_lambda_closure(nfa, [start_state])

for i in input_string:
    current_states = transition(nfa, current_states, i)
    current_states = compute_lambda_closure(nfa, current_states)

print(current_states)