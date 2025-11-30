import json
import time
import os

# --- Configurações e Simulação de Banco de Dados ---

DB_FILE = 'foco_simples_data.json'


def load_data():
    """Carrega os dados de usuários e perfis de estudo do arquivo DB_FILE."""
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        # Cria um arquivo JSON vazio se não existir
        return {}
    except json.JSONDecodeError:
        # Lida com arquivo JSON corrompido
        print("Atenção: Arquivo de dados corrompido, reiniciando com banco vazio.")
        return {}


def save_data(data):
    """Salva os dados de usuários no arquivo DB_FILE."""
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


# --- Funções do Módulo Black-Box (Entrada) ---

def register_user(db):
    """
    Simula o registro do usuário e senha.
    Estas informações são a primeira 'entrada rasa' do sistema.
    """
    print("\n--- MÓDULO 1: CADASTRO DO USUÁRIO (Input Raso da Black-Box) ---")
    while True:
        username = input("Defina seu nome de usuário: ").strip()
        if not username:
            print("O nome de usuário não pode ser vazio.")
            continue
        if username in db:
            print(f"O usuário '{username}' já existe. Tente outro nome.")
            continue
        break

    password = input("Defina sua senha (apenas para simulação): ").strip()

    # Armazenamento simulado no 'banco de dados' (DB_FILE)
    db[username] = {
        "senha": password,  # Em um app real, usariamos criptografia (hashing)
        "perfil_estudo": {}
    }

    print(f"\n✅ Usuário '{username}' cadastrado com sucesso e armazenado no DB.")
    save_data(db)
    return username


def setup_study_profile(db, username):
    """
    Configura o perfil detalhado de estudo (Input de Foco/Planejamento).
    """
    print("\n--- MÓDULO 2: CONFIGURAÇÃO DE FOCO (Input Detalhado) ---")

    # 1. Tempo de Estudo (Pomodoro)
    while True:
        try:
            tempo_foco = int(input("Tempo de foco desejado (em minutos, ex: 25 para Pomodoro): "))
            if tempo_foco <= 0:
                print("O tempo de foco deve ser maior que zero.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

    # 2. Dias e Horário Ideal
    dias = input("Dias preferidos para estudo (ex: seg, qua, sex): ").strip().split(',')
    horario = input("Horário ideal para estudar (ex: 14:00): ").strip()

    # 3. Matérias para Foco
    materias = input("Matérias de foco (separadas por vírgula, ex: Matemática, Física): ").strip().split(',')

    # Armazenando o perfil de estudo na 'Black-Box'
    db[username]['perfil_estudo'] = {
        "tempo_foco_minutos": tempo_foco,
        "dias_preferidos": [d.strip().capitalize() for d in dias if d.strip()],
        "horario_ideal": horario,
        "materias_foco": [m.strip().capitalize() for m in materias if m.strip()],
        "sessoes_completadas": 0
    }

    print("\n✅ Perfil de estudo salvo na Black-Box para uso futuro.")
    save_data(db)
    return db[username]


# --- Função do Módulo Black-Box (Processo e Output) ---

def simulate_black_box(profile):
    """
    Simula o funcionamento interno da Black-Box: Processo e Geração de Output.
    """
    print("\n--- MÓDULO 3: PROCESSO DE FOCO SIMULADO (Black-Box em Ação) ---")

    tempo_foco = profile['perfil_estudo']['tempo_foco_minutos']
    materias = ', '.join(profile['perfil_estudo']['materias_foco'])

    print(
        f"** {profile['perfil_estudo']['horario_ideal']} | Dias: {', '.join(profile['perfil_estudo']['dias_preferidos'])} **")
    print("---------------------------------------------------------------")
    print(f"INICIANDO FOCO: {tempo_foco} minutos na(s) matéria(s): {materias}")
    print("A Black-Box está agora 'bloqueando' distrações e iniciando o timer...")

    # Simulação do Timer (Apenas espera 5 segundos para fins de demonstração)
    print(f"(Simulando {tempo_foco} minutos de foco... Aguarde 5 segundos.)")
    time.sleep(5)

    # Output da Black-Box
    print("\n✅ SESSÃO DE FOCO CONCLUÍDA! (Output Gerado)")

    # Atualiza o Output de Feedback
    profile['perfil_estudo']['sessoes_completadas'] += 1

    print("---------------------------------------------------------------")
    print(f"FEEDBACK RÁPIDO (OUTPUT):")
    print(f"- Sucesso: 1 Sessão Pomodoro de {tempo_foco} minutos completada.")
    print(f"- Próxima Ação: Pausa Curta (5 minutos) sugerida.")
    print(f"- Total de Sessões Completadas: {profile['perfil_estudo']['sessoes_completadas']}")
    print("---------------------------------------------------------------")


# --- Função Principal ---

def main():
    """Função principal que orquestra o fluxo do programa."""
    print("===============================================================")
    print("       PROGRAMA FOCO SIMPLES (MODELO BLACK-BOX) V.1.0          ")
    print("===============================================================")

    db = load_data()
    current_user = None

    # Etapa 1: Login ou Cadastro (Input Raso)
    print("\nEscolha uma opção:")
    print("1. Cadastrar novo usuário")
    print("2. Fazer login (usar dados existentes)")

    choice = input("Opção (1 ou 2): ").strip()
    # SIMULAÇÃO DE INPUT: '1' (Cadastrar novo usuário)

    if choice == '1':
        current_user = register_user(db)
        # SIMULAÇÃO DE INPUTS para register_user:
        #   - Nome de usuário: 'loreco'
        #   - Senha: 'loreco01'

        user_profile = setup_study_profile(db, current_user)
        # SIMULAÇÃO DE INPUTS para setup_study_profile:
        #   - Tempo de foco: '30'
        #   - Dias preferidos: 'seg, qua, sex'
        #   - Horário ideal: '19:00'
        #   - Matérias de foco: 'Programação, Inglês'

    elif choice == '2':
        username = input("Digite seu nome de usuário: ").strip()
        if username in db:
            # Simulação de verificação de senha
            password = input("Digite sua senha (não verificada neste script): ")
            current_user = username
            user_profile = db[current_user]
            print(f"Bem-vindo de volta, {current_user}!")

            if not user_profile['perfil_estudo']:
                print("Seu perfil de estudo não está configurado. Configurando agora...")
                user_profile = setup_study_profile(db, current_user)

        else:
            print("Usuário não encontrado. Saindo do programa.")
            return
    else:
        print("Opção inválida. Saindo do programa.")
        return

    # Etapa 2: Execução da Black-Box (Processo)
    input("\nPressione ENTER para iniciar a simulação da Black-Box e forçar o foco...")
    # SIMULAÇÃO DE INPUT: ENTER
    simulate_black_box(user_profile)

    # Salva o novo estado (com o número de sessões completadas)
    save_data(db)
    print("\nPrograma encerrado. Seus dados foram salvos em 'foco_simples_data.json'.")


if __name__ == "__main__":
    main()