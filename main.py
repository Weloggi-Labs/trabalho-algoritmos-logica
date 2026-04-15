pecas = []
caixa_atual = []
caixas_fechadas = []


def validar_peca(peso, cor, comprimento):
    motivos_reprovacao = []

    cor = cor.strip().lower()

    if peso < 95 or peso > 105:
        motivos_reprovacao.append("Peso fora da faixa permitida (95g a 105g)")

    if cor != "azul" and cor != "verde":
        motivos_reprovacao.append("Cor inválida (apenas azul ou verde)")

    if comprimento < 10 or comprimento > 20:
        motivos_reprovacao.append("Comprimento fora da faixa permitida (10cm a 20cm)")

    if len(motivos_reprovacao) == 0:
        status = "aprovada"
    else:
        status = "reprovada"

    return status, motivos_reprovacao


def id_ja_existe(id_peca):
    for peca in pecas:
        if peca["id"] == id_peca:
            return True
    return False


def reorganizar_caixas():
    global caixa_atual, caixas_fechadas

    caixa_atual = []
    caixas_fechadas = []

    aprovadas = []
    for peca in pecas:
        if peca["status"] == "aprovada":
            aprovadas.append(peca)

    for peca in aprovadas:
        caixa_atual.append(peca)

        if len(caixa_atual) == 10:
            caixas_fechadas.append(caixa_atual.copy())
            caixa_atual.clear()


def armazenar_em_caixa(peca):
    global caixa_atual, caixas_fechadas

    caixa_atual.append(peca)

    if len(caixa_atual) == 10:
        caixas_fechadas.append(caixa_atual.copy())
        caixa_atual.clear()
        print("Caixa fechada com 10 peças. Nova caixa iniciada.")


def cadastrar_peca():
    print("\n--- CADASTRAR NOVA PEÇA ---")

    id_peca = input("Digite o ID da peça: ").strip()

    if id_ja_existe(id_peca):
        print("Erro: já existe uma peça cadastrada com esse ID.")
        return

    try:
        peso = float(input("Digite o peso da peça: "))
        cor = input("Digite a cor da peça: ").strip()
        comprimento = float(input("Digite o comprimento da peça: "))
    except ValueError:
        print("Erro: peso e comprimento devem ser números.")
        return

    status, motivos = validar_peca(peso, cor, comprimento)

    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor.strip().lower(),
        "comprimento": comprimento,
        "status": status,
        "motivos_reprovacao": motivos
    }

    pecas.append(peca)

    if status == "aprovada":
        armazenar_em_caixa(peca)
        print(f"Peça {id_peca} APROVADA e armazenada.")
    else:
        print(f"Peça {id_peca} REPROVADA.")
        print("Motivos:")
        for motivo in motivos:
            print("-", motivo)


def listar_pecas():
    print("\n--- LISTAR PEÇAS APROVADAS/REPROVADAS ---")

    if len(pecas) == 0:
        print("Nenhuma peça cadastrada.")
        return

    print("\nPEÇAS APROVADAS:")
    encontrou_aprovada = False
    for peca in pecas:
        if peca["status"] == "aprovada":
            encontrou_aprovada = True
            print(
                f'ID: {peca["id"]} | Peso: {peca["peso"]} | '
                f'Cor: {peca["cor"]} | Comprimento: {peca["comprimento"]}'
            )

    if not encontrou_aprovada:
        print("Nenhuma peça aprovada.")

    print("\nPEÇAS REPROVADAS:")
    encontrou_reprovada = False
    for peca in pecas:
        if peca["status"] == "reprovada":
            encontrou_reprovada = True
            print(
                f'ID: {peca["id"]} | Peso: {peca["peso"]} | '
                f'Cor: {peca["cor"]} | Comprimento: {peca["comprimento"]}'
            )
            print("Motivos:")
            for motivo in peca["motivos_reprovacao"]:
                print("-", motivo)
            print("-" * 40)

    if not encontrou_reprovada:
        print("Nenhuma peça reprovada.")


def remover_peca():
    print("\n--- REMOVER PEÇA CADASTRADA ---")

    if len(pecas) == 0:
        print("Nenhuma peça cadastrada.")
        return

    id_peca = input("Digite o ID da peça que deseja remover: ").strip()

    for peca in pecas:
        if peca["id"] == id_peca:
            pecas.remove(peca)
            reorganizar_caixas()
            print(f"Peça {id_peca} removida com sucesso.")
            return

    print("Peça não encontrada.")


def listar_caixas_fechadas():
    print("\n--- LISTAR CAIXAS FECHADAS ---")

    if len(caixas_fechadas) == 0:
        print("Nenhuma caixa fechada até o momento.")
        return

    for i, caixa in enumerate(caixas_fechadas, start=1):
        print(f"\nCaixa {i}:")
        for peca in caixa:
            print(
                f'ID: {peca["id"]} | Peso: {peca["peso"]} | '
                f'Cor: {peca["cor"]} | Comprimento: {peca["comprimento"]}'
            )


def gerar_relatorio_final():
    print("\n--- RELATÓRIO FINAL ---")

    total_aprovadas = 0
    total_reprovadas = 0
    motivos_reprovacao = {}

    for peca in pecas:
        if peca["status"] == "aprovada":
            total_aprovadas += 1
        else:
            total_reprovadas += 1
            for motivo in peca["motivos_reprovacao"]:
                if motivo in motivos_reprovacao:
                    motivos_reprovacao[motivo] += 1
                else:
                    motivos_reprovacao[motivo] = 1

    print(f"Total de peças aprovadas: {total_aprovadas}")
    print(f"Total de peças reprovadas: {total_reprovadas}")
    print(f"Quantidade de caixas utilizadas: {len(caixas_fechadas)}")
    print(f"Peças na caixa atual (ainda não fechada): {len(caixa_atual)}")

    print("\nMotivos de reprovação:")
    if len(motivos_reprovacao) == 0:
        print("Nenhum motivo registrado.")
    else:
        for motivo, quantidade in motivos_reprovacao.items():
            print(f"- {motivo}: {quantidade} ocorrência(s)")


def exibir_menu():
    print("\n==============================")
    print(" SISTEMA DE CONTROLE DE PEÇAS ")
    print("==============================")
    print("1. Cadastrar nova peça")
    print("2. Listar peças aprovadas/reprovadas")
    print("3. Remover peça cadastrada")
    print("4. Listar caixas fechadas")
    print("5. Gerar relatório final")
    print("0. Sair")


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas_fechadas()
        elif opcao == "5":
            gerar_relatorio_final()
        elif opcao == "0":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida. Tente novamente.")


main()