def cadastrar_funcionario (nome, cargo, salario) :
  funcionario = {
    "nome" : nome,
    "cargo" : cargo,
    "salario" : salario
  }
  return funcionario

def calcular_salario_final (salario, bonus) : 
  return salario + bonus

def exibir_funcionario(funcionario, bonus, salario_final):
    print("\n========== DADOS DO FUNCIONÁRIO ==========")
    print(f"Nome: {funcionario['nome']}")
    print(f"Cargo: {funcionario['cargo']}")
    print(f"Salário Base: R$ {funcionario['salario']:.2f}")
    print(f"Bônus: R$ {bonus:.2f}")
    print(f"Salário Final: R$ {salario_final:.2f}")
    print("===========================================")

nome = input("Informe o nome do funcionário: ")
cargo = input("Informe o cargo do funcionário: ")
salario = float(input("Informe o salário do funcionário: R$ "))

funcionario = cadastrar_funcionario(nome, cargo, salario)

calcular_bonus = lambda salario: salario * 0.10

bonus = calcular_bonus(funcionario["salario"])

salario_final = calcular_salario_final(
    funcionario["salario"],
    bonus
)

exibir_funcionario(
    funcionario,
    bonus,
    salario_final
)