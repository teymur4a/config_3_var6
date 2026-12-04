# Первый вектор
acc = 1
mem[100] = acc
acc = 2
mem[101] = acc
acc = 3
mem[102] = acc
acc = 5
mem[103] = acc
acc = 268435456
mem[104] = acc

# Вектор величин сдвига
acc = 31
mem[105] = acc
acc = 31
mem[106] = acc
acc = 32
mem[107] = acc
acc = 33
mem[108] = acc
acc = 4
mem[109] = acc

# Результат в ячейках 110–114
acc = mem[100]
acc = acc << mem[105]
mem[110] = acc
acc = mem[101]
acc = acc << mem[106]
mem[111] = acc
acc = mem[102]
acc = acc << mem[107]
mem[112] = acc
acc = mem[103]
acc = acc << mem[108]
mem[113] = acc
acc = mem[104]
acc = acc << mem[109]
mem[114] = acc
