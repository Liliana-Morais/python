import os
import time
import globais

def limpa():
  if(os.name == "nt"): os.system("cls")
  else: os.system("clear")

def aguardar(segundos): time.sleep(segundos)

def animar(frase, tempo):
  limpa()
  print(frase, end="",flush=True)
  aguardar(tempo)
  print(".",end="",flush=True)
  aguardar(tempo)
  print(".",end="",flush=True)
  aguardar(tempo)
  print(".",end="",flush=True)
  aguardar(tempo)
  limpa()

def premir_enter(): input("\nPrima <ENTER> para continuar...")






def exibir_menu():
  animar("Aguarde", 0.2)
  print("=== Loja Python ===\n")
  print("1 - Registar produto")
  print("2 - Editar produto")
  print("3 - Apagar produto")
  print("4 - Listar produtos\n")
  print("5 - Vender")
  print("6 - Listar vendas\n")
  print("0 - Sair\n ")
  return int(input("- Opção: "))



def registar_produto():
  print("--- Registar Produto ---\n")

  nome = input("- Digite o nome do novo produto: ")
  preco = float(input("- Digite o preço deste produto: "))
  quantidade = int(input("- Digite a quantidade deste produto: "))

  novo_produto = {"Nome": nome, "Preço": preco, "Quantidade": quantidade}
  globais.lista_de_produtos.append(novo_produto)
  print("\n--- SUCESSO! ---")



def editar_produto():
  print("--- Editar Produto ---\n")
  i = 1
  for produto in globais.lista_de_produtos:
    print(f"#{i} - (Nome: {produto['Nome']}) (Preço: {produto['Preço']:.2f} €) (Quantidade: {produto['Quantidade']})")
    i += 1

  id = int(input("\n- Digite o ID do produto que quer editar: ")) -1

  print()

  if id >= 0 and id < len(globais.lista_de_produtos):
    produto_a_editar = globais.lista_de_produtos[id]

    print(f"#{id + 1} - (Nome: {produto_a_editar['Nome']}) (Preço: {produto_a_editar['Preço']:.2f} €) (Quantidade: {produto_a_editar['Quantidade']})\n")

    print("--- Menu de Edição ---\n")
    print("1 - Nome")
    print("2 - Preço")
    print("3 - Quantidade\n")
    print("0 - Cancelar\n")

    opcao = int(input("- Opção: "))

    print()

    if opcao == 1:
      nome = input(f"- Digite o nome para substituir ({produto_a_editar['Nome']}): ")
      produto_a_editar['Nome'] = nome
      print("\n--- SUCESSO! ---")
    elif opcao == 2:
      preco = float(input(f"- Digite o preço para substituir ({produto_a_editar['Preço']:.2f} €): "))
      produto_a_editar['Preço'] = preco
      print("\n--- SUCESSO! ---")
    elif opcao == 3:
      quantidade = int(input(f"- Digite a quantidade para substituir ({produto_a_editar['Quantidade']}): "))
      produto_a_editar['Quantidade'] = quantidade
      print("\n--- SUCESSO! ---")
    elif opcao == 0:
      print("--- EDIÇÃO CANCELADA! ---")
    else: print("--- OPÇÃO INVÁLIDA! ---")

  else: print("--- ID INVÁLIDO! ---")



def apagar_produto(): 
  print("--- Apagar Produto ---\n")
  i = 1
  for produto in globais.lista_de_produtos:
    print(f"#{i} - (Nome: {produto['Nome']}) (Preço: {produto['Preço']:.2f} €) (Quantidade: {produto['Quantidade']})")
    i += 1

  id = int(input("\n- Digite o ID do produto que quer apagar: ")) -1

  if id >= 0 and id < len(globais.lista_de_produtos):
    globais.lista_de_produtos.pop(id)
    print("\n--- SUCESSO! ---")
  else: print("\n--- ID INVÁLIDO! ---")



def listar_produtos():
  print("--- Lista de Produtos ---\n")
  i = 1
  for produto in globais.lista_de_produtos:
    print(f"#{i} - (Nome: {produto['Nome']}) (Preço: {produto['Preço']:.2f} €) (Quantidade: {produto['Quantidade']})")
    i += 1



def vender(): 
  print("--- Vender Produto ---\n")
  i = 1
  for produto in globais.lista_de_produtos:
    print(f"#{i} - (Nome: {produto['Nome']}) (Preço: {produto['Preço']:.2f} €) (Quantidade: {produto['Quantidade']})")
    i += 1

  id = int(input("\n- Digite o ID do produto que quer vender: ")) -1

  if id >= 0 and id < len(globais.lista_de_produtos):
    produto_a_vender = globais.lista_de_produtos[id]

    quantidade_a_vender = int(input(f"\n- Digite a quantidade de ({produto_a_vender['Nome']}) que será vendida: "))

    if quantidade_a_vender > 0 and quantidade_a_vender <= produto_a_vender['Quantidade']:
      produto_a_vender['Quantidade'] -= quantidade_a_vender

      valor_da_venda = produto_a_vender['Preço'] * quantidade_a_vender
      globais.soma_total_vendas += valor_da_venda
      
      nova_venda = {
        "ID": len(globais.lista_de_vendas) + 1,
        "Nome": produto_a_vender['Nome'],
        "Preço": produto_a_vender['Preço'],
        "Quantidade": quantidade_a_vender,
        "Valor Total": valor_da_venda
      }

      globais.lista_de_vendas.append(nova_venda)

      print(f"\nVenda #{nova_venda['ID']} - {nova_venda['Nome']} ({nova_venda['Preço']:.2f} €) x ({nova_venda['Quantidade']} uni.) = ({nova_venda['Valor Total']:.2f} €)")

      print("\n--- SUCESSO! ---")

    else: print("\n--- QUANTIDADE INVÁLIDA! ---")

  else: print("\n--- ID INVÁLIDO! ---")


def listar_vendas(): 
  print("--- Lista de Vendas ---\n")

  for vendas in globais.lista_de_vendas:
    print(f"Venda #{vendas['ID']} - {vendas['Nome']} ({vendas['Preço']:.2f} €) x ({vendas['Quantidade']} uni.) = ({vendas['Valor Total']:.2f} €)")

  print(f"\nValor total das vendas: ({globais.soma_total_vendas:.2f} €)")