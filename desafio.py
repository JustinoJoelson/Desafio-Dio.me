"""Pequenas funções utilitárias para o desafio: criação de usuário e conta.

Fornece:
- criar_usuario(nome, cpf, data_nascimento) -> dict
- criar_conta(agencia, numero_conta, usuario, tipo='corrente', saldo=0.0) -> dict

As funções realizam validações básicas e retornam dicionários representando
os objetos do sistema.
"""


def criar_usuario(nome, cpf, data_nascimento=None, usuarios=None):
    """Cria e retorna um dicionário representando um usuário.

    Parâmetros:
    - nome: str (obrigatório, não vazio)
    - cpf: str (obrigatório, não vazio)
    - data_nascimento: str (opcional)
    - usuarios: list (opcional) lista de usuários para verificar CPF duplicado

    Retorna um dict com as chaves 'nome', 'cpf' e 'data_nascimento'.
    Lança ValueError se nome ou cpf forem inválidos ou se CPF já existir.
    """
    if not nome or not isinstance(nome, str):
        raise ValueError("Nome inválido. Deve ser uma string não vazia.")
    if not cpf or not isinstance(cpf, str):
        raise ValueError("CPF inválido. Deve ser uma string não vazia.")
    
    # Se lista de usuários fornecida, verifica CPF duplicado
    if usuarios is not None:
        cpf_proc = cpf.strip()
        if buscar_usuario_por_cpf(cpf_proc, usuarios):
            raise ValueError(f"Já existe um usuário cadastrado com o CPF {cpf_proc}.")

    usuario = {
        "nome": nome.strip(),
        "cpf": cpf.strip(),
        "data_nascimento": data_nascimento,
    }
    return usuario


def criar_conta(agencia, numero_conta, usuario, tipo="corrente", saldo=0.0, contas=None):
    """Cria e retorna um dicionário representando uma conta bancária.

    Parâmetros:
    - agencia: str (ex.: '0001')
    - numero_conta: str (ex.: '12345-6')
    - usuario: dict (deve ser um dicionário criado por criar_usuario)
    - tipo: str, opcional (padrão 'corrente')
    - saldo: float, opcional (padrão 0.0)
    - contas: list (opcional) lista de contas para verificar duplicidade

    Retorna um dict com as chaves 'agencia', 'numero', 'usuario', 'tipo' e 'saldo'.
    Lança ValueError em entradas inválidas ou se conta já existir.
    """
    if not agencia or not isinstance(agencia, str):
        raise ValueError("Agência inválida. Deve ser uma string não vazia.")
    if not numero_conta or not isinstance(numero_conta, str):
        raise ValueError("Número da conta inválido. Deve ser uma string não vazia.")
    if not isinstance(usuario, dict) or "nome" not in usuario:
        raise ValueError("Usuário inválido. Passe um dicionário criado por criar_usuario.")
    
    # Se lista de contas fornecida, verifica duplicidade
    if contas is not None:
        if buscar_conta(numero_conta, agencia, contas):
            raise ValueError(f"Já existe uma conta {numero_conta} na agência {agencia}.")
        
        # Verifica se usuário já tem conta do mesmo tipo
        for c in contas:
            if c["usuario"]["cpf"] == usuario["cpf"] and c["tipo"] == tipo:
                raise ValueError(f"Usuário já possui uma conta {tipo}.")
    
    try:
        saldo = float(saldo)
    except Exception:
        raise ValueError("Saldo inválido. Deve ser numérico.")

    conta = {
        "agencia": agencia.strip(),
        "numero": numero_conta.strip(),
        "usuario": usuario,
        "tipo": tipo,
        "saldo": saldo,
    }
    return conta


def buscar_usuario_por_cpf(cpf, usuarios):
    """Retorna o usuário cujo CPF coincide com o informado, ou None."""
    cpf_proc = cpf.strip()
    for u in usuarios:
        if u.get("cpf") == cpf_proc:
            return u
    return None


def buscar_conta(numero, agencia, contas):
    """Retorna a conta que corresponde ao número e agência informados, ou None."""
    numero_proc = numero.strip()
    agencia_proc = agencia.strip()
    for c in contas:
        if c["numero"] == numero_proc and c["agencia"] == agencia_proc:
            return c
    return None

def depositar(conta, valor, extrato):
    """Deposita um valor em uma conta específica.
    
    Parâmetros:
    - conta: dict - a conta que receberá o depósito
    - valor: float - valor a ser depositado
    - extrato: str - extrato atual para adicionar a operação
    
    Retorna: (conta, extrato) atualizados
    """
    if valor > 0:
        conta["saldo"] += valor
        extrato += f"Depósito na conta {conta['numero']}: R$ {valor:.2f}\n"
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
    else:
        print("Operação falhou! O valor informado é inválido.")
    return conta, extrato


def selecionar_conta(contas, mensagem="Selecione uma conta"):
    """Mostra lista de contas e permite usuário selecionar uma.
    
    Retorna a conta selecionada ou None se não houver contas/usuário cancelar.
    """
    if not contas:
        print("Nenhuma conta cadastrada.")
        return None
        
    print("\n================ CONTAS =================")
    for i, conta in enumerate(contas, start=1):
        print(f"\n{i}. Conta: {conta['numero']}")
        print(f"   Titular: {conta['usuario']['nome']}")
        print(f"   Saldo: R$ {conta['saldo']:.2f}")
    print("=========================================")
    
    while True:
        try:
            escolha = input(f"\n{mensagem} (1-{len(contas)} ou 0 para cancelar): ")
            if escolha == "0":
                return None
            
            indice = int(escolha) - 1
            if 0 <= indice < len(contas):
                return contas[indice]
            else:
                print("Número de conta inválido.")
        except ValueError:
            print("Por favor, digite um número válido.")


def sacar(saldo, valor, extrato, numero_saques, limite, LIMITE_SAQUES):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= LIMITE_SAQUES

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")
    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!")
    else:
        print("Operação falhou! O valor informado é inválido.")

    return saldo, extrato, numero_saques


def obter_valor(prompt):
    """Lê um valor do usuário e tenta converter para float.

    Retorna o float em caso de sucesso, ou None se a entrada for inválida
    (ex.: string vazia ou não numérica)."""
    entrada = input(prompt)
    try:
        valor = float(entrada)
    except ValueError:
        print("Operação falhou! Valor inválido. Certifique-se de digitar um número.")
        return None
    return valor



def exibir_extrato(saldo, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def listar_contas(contas):
    """Lista todas as contas cadastradas."""
    print("\n================ CONTAS =================")
    if not contas:
        print("Nenhuma conta cadastrada.")
    for conta in contas:
        titular = conta["usuario"]["nome"]
        agencia = conta["agencia"]
        numero = conta["numero"]
        saldo = conta["saldo"]
        print(f"\nTitular: {titular}")
        print(f"Agência: {agencia}")
        print(f"C/C: {numero}")
        print(f"Saldo: R$ {saldo:.2f}")
    print("=========================================")


menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[nu] Novo usuário
[nc] Nova conta
[lc] Listar contas
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = []
contas = []
if __name__ == "__main__":
    while True:
        opcao = input(menu)

        if opcao == "d":
            if not contas:
                print("Nenhuma conta cadastrada. Use 'nc' para criar uma conta primeiro.")
                continue
                
            # Selecionar conta para depósito
            conta_dep = selecionar_conta(contas, "Selecione a conta para depósito")
            if conta_dep is None:
                continue
                
            # Obter valor e realizar depósito
            valor = obter_valor("Informe o valor do depósito: ")
            if valor is None or valor <= 0:
                continue
                
            # Encontrar e atualizar a conta na lista
            for i, c in enumerate(contas):
                if c["numero"] == conta_dep["numero"]:
                    contas[i], extrato = depositar(c, valor, extrato)
                    break

        elif opcao == "s":
            valor = obter_valor("Informe o valor do saque: ")
            if valor is None:
                continue
            # ordem dos parâmetros: saldo, valor, extrato, numero_saques, limite, LIMITE_SAQUES
            saldo, extrato, numero_saques = sacar(
                saldo, valor, extrato, numero_saques, limite, LIMITE_SAQUES
            )

        elif opcao == "e":
            exibir_extrato(saldo, extrato)

        elif opcao == "nu":
            # Criar novo usuário
            nome = input("Nome do usuário: ")
            cpf = input("CPF: ")
            data = input("Data de nascimento (opcional): ")
            try:
                usuario = criar_usuario(nome, cpf, data or None, usuarios=usuarios)
            except ValueError as e:
                print(f"Falha ao criar usuário: {e}")
                continue
            usuarios.append(usuario)
            print("Usuário criado com sucesso!")

        elif opcao == "nc":
            # Criar nova conta — exige usuário existente
            if not usuarios:
                print("Nenhum usuário cadastrado. Crie um usuário com 'nu' antes de criar uma conta.")
                continue
            cpf = input("Informe o CPF do titular da conta: ")
            usuario = buscar_usuario_por_cpf(cpf, usuarios)
            if not usuario:
                print("Usuário não encontrado. Use 'nu' para criar o usuário primeiro.")
                continue
            agencia = input("Agência: ")
            numero = input("Número da conta: ")
            tipo = input("Tipo (corrente/poupança) [corrente]: ") or "corrente"
            try:
                conta = criar_conta(agencia, numero, usuario, tipo=tipo, contas=contas)
            except ValueError as e:
                print(f"Falha ao criar conta: {e}")
                continue
            contas.append(conta)
            print("Conta criada com sucesso!")
            
        elif opcao == "lc":
            listar_contas(contas)

        elif opcao == "q":
            break

        elif opcao == " ":
            continue

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")