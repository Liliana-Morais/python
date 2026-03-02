from funcoes import *
import globais



limpa()

opcao = None

while(opcao != 0):
  opcao = exibir_menu()

  animar("Aguarde", 0.2)
  
  if(opcao == 1): registar_produto()
  elif(opcao == 2): editar_produto()
  elif(opcao == 3): apagar_produto()
  elif(opcao == 4): listar_produtos()
  elif(opcao == 5): vender()
  elif(opcao == 6): listar_vendas()
  elif(opcao == 0): animar("A sair", 0.2)
  else: print("--- OPÇÃO INVÁLIDA ---\n")

  if opcao != 0: premir_enter()

aguardar(2)


print("\n\n")