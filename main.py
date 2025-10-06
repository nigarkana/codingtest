


# Double underscore d + under dunder
if __name__ == "__main__":
    x = 1
    y = 1
    z = 2
    n = 3

    output = []

    # for i in range(x+1):
    #     for j in range(y+1):
    #         for k in range(z+1):
    #             if (i + j + k) != n:
    #                 output.append((i, j, k))
    #

    for i in range(x+1):
        for j in range(y+1):
            for k in range(z+1):
                output.append([i, j, k]) if (i+j+k) != n else None



    print(output)

    output1 = []
    output2 = []

    [output1.append([i,j,k]) if (i+j+k) != n else None for i in range(x+1) for j in range(y+1) for k in range(z+1)]
    [output2.append([i,j,k])if (i+j+k) !=n else None for i in range(x+1) for j in range (y+1) for k in range(z+1)]
    print(output1)
    print([k*k for k in range(4)])

