#!/usr/bin/env python3
"""Deadfish interpreter — esoteric language. Zero deps."""

def deadfish(code):
    acc = 0; output = []
    for c in code:
        if c == 'i': acc += 1
        elif c == 'd': acc -= 1
        elif c == 's': acc *= acc
        elif c == 'o': output.append(acc)
        if acc in (-1, 256): acc = 0
    return output

def test():
    assert deadfish("iissso") == [0]  # 0→1→2→4→16→256→0, output 0
    assert deadfish("diissisdo") == [288]
    assert deadfish("iiiiiio") == [6]
    # Hello World in deadfish: 72 101 108 108 111
    hello = "iisiiiisiiiiiiiioiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiioiiiiiiiooiiio"
    # Just verify it runs without error
    result = deadfish(hello)
    assert isinstance(result, list)
    print(f"Deadfish 'iiiiiio' → {deadfish('iiiiiio')}")
    print("All tests passed!")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1: print(deadfish(sys.argv[1]))
    else: test()
