print("Substitua os valores das variáveis a, b e c" \
" com valores booleanos (True ou False) para" \
" que result seja avaliado como False.")

a = True
b =False
c = True

result = (a and b) or (b and c) and (a or c)
print(result)