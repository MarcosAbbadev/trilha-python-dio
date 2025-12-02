salario = 2000


def salario_bonus(bonus, lista):
    global salario
    
    lista_auxiliar = lista.copy()
    lista_auxiliar.append(2)
    print(f"lista_auxiliar = {lista_auxiliar}")  # [1, 2]
    
    salario += bonus
    return salario


lista = [1]
salario_com_bonus = salario_bonus(500, lista)  # 2500
print(salario_com_bonus) # 2500
print(lista)  # [1, 2]
