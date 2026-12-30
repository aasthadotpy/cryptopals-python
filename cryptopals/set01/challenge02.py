'''
Set 1, challenge 2:
Write a function that takes two equal-length buffers 
and produces their XOR combination
'''

def fixed_xor(left: str, right: str) -> str:

    left_bytes = bytes.fromhex(left)
    right_bytes = bytes.fromhex(right)

    # Compare decoded lengths: hex text may contain whitespace, and zip()
    # would otherwise stop silently at the end of the shorter buffer.
    if len(left_bytes) != len(right_bytes):
        raise ValueError("Input buffers should be of equal length")

    result = bytes(a ^ b for a, b in zip(left_bytes, right_bytes))

    return result.hex()

if __name__ == "__main__":
    left = input("Enter the first hex string: ")
    right = input("Enter the second hex string: ")
    result = fixed_xor(left, right)
    print("XOR result: ", result)
