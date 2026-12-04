# Исходный массив, адреса 100–104
acc = 12
mem[100] = acc
acc = 0
mem[101] = acc
acc = 5
mem[102] = acc
acc = 17
mem[103] = acc
acc = 33
mem[104] = acc

# Копия, адреса 105–109
acc = mem[100]
mem[105] = acc
acc = mem[101]
mem[106] = acc
acc = mem[102]
mem[107] = acc
acc = mem[103]
mem[108] = acc
acc = mem[104]
mem[109] = acc
