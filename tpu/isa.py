def get_instructions():
    return [
        # Memory instructions
        {"name": "LW", "desc": "Load word from memory"},
        {"name": "LB", "desc": "Load byte from memory"},
        {"name": "LH", "desc": "Load halfword from memory"},
        {"name": "SW", "desc": "Store word at memory address"},
        {"name": "SB", "desc": "Store byte at memory address"},
        {"name": "SH", "desc": "Store halfword at memory address"},

        # Vector memory ops
        {"name": "VLD", "desc": "Load vector register vN from memory address in uN (v1 = mem[u1])"},
        {"name": "VST", "desc": "Store vector register vN to memory address in uN (mem[u1] = v1)"},

        # Accumulation ops
        {"name": "ACC", "desc": "Accumulate (sum) all elements of a vector (u1 = sum(v1))"},
        {"name": "MACC", "desc": "Multiply-accumulate all elements of a vector (u1 = mul(v1))"},

        # Element-wise vector arithmetic (64-bit elements)
        {"name": "EADD", "desc": "Element-wise addition: v1 = v2 + v3"},
        {"name": "ESUB", "desc": "Element-wise subtraction: v1 = v2 - v3"},
        {"name": "EMUL", "desc": "Element-wise multiplication: v1 = v2 * v3"},
        {"name": "EDIVMOD", "desc": "Element-wise division and modulus: v1 = v2 / v3 (and remainder)"},

        # Scalar-vector mixed arithmetic (64-bit)
        {"name": "SADD", "desc": "Add scalar and vector: v1 = u1 + v2"},
        {"name": "SSUB", "desc": "Subtract scalar and vector: v1 = u1 - v2"},
        {"name": "SMUL", "desc": "Multiply scalar and vector: v1 = u1 * v2"},
        {"name": "SDIVMOD", "desc": "Divide scalar and vector: v1 = u1 / v2 (and remainder)"},

        # Scalar ALU ops (for u0..u7)
        {"name": "ADD", "desc": "Add two scalars"},
        {"name": "SUB", "desc": "Subtract two scalars"},
        {"name": "MUL", "desc": "Multiply two scalars"},
        {"name": "DIVMOD", "desc": "Divide and modulus between two scalars"},

        # Matrix control ops
        {"name": "SetA", "desc": "Set matrix A base address and dimensions (width, height)"},
        {"name": "SetB", "desc": "Set matrix B base address and dimensions (width, height)"},
        {"name": "Matmul", "desc": "Perform matrix multiplication using A and B matrices"},
    ]

