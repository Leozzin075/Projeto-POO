import datetime


class Funcionario:

    #Representa um funcionário da clínica com suas informações.

    def __init__(self, id, nome, cargo, salario, horario, telefone, email):
        self.id = id
        self.nome = nome
        self.cargo = cargo
        self.salario = salario
        self.horario = horario
        self.telefone = telefone
        self.email = email

    def __str__(self):
        #Retorna uma representação em string do funcionário para exibição.

        return (f"ID: {self.id}\n"
                f"Nome: {self.nome}\n"
                f"Cargo: {self.cargo}\n"
                f"Salário: R$ {self.salario:.2f}\n"
                f"Horário: {self.horario}\n"
                f"Telefone: {self.telefone}\n"
                f"Email: {self.email}\n"
                "--------------------------------")


class SistemaGestaoFuncionarios:
    #Gerencia todas as operações de CRUD e funcionalidades adicionais para os funcionários.

    def __init__(self):
        # A lista `banco_de_dados` simula o armazenamento em memória.
        self.banco_de_dados = []
        self.log_auditoria = []
        self.proximo_id = 1

    def _registrar_log(self, acao):
        #Registra uma ação no log de auditoria com data e hora.
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_auditoria.append(f"[{timestamp}] - {acao}")

    def adicionar_funcionario(self):
        #Módulo de Cadastro: Adiciona um novo funcionário ao sistema.
        print("\n--- Adicionar Novo Funcionário ---")
        nome = input("Digite o nome completo: ")
        cargo = input("Digite o cargo (ex: Médico, Enfermeiro, Recepcionista): ")
        salario_str = input("Digite o salário (ex: 3500.50): ")
        horario = input("Digite o horário de trabalho (ex: 8h-17h): ")
        telefone = input("Digite o telefone: ")
        email = input("Digite o email: ")

        try:
            salario = float(salario_str)
            novo_funcionario = Funcionario(self.proximo_id, nome, cargo, salario, horario, telefone, email)
            self.banco_de_dados.append(novo_funcionario)
            self._registrar_log(f"Funcionário '{nome}' (ID: {self.proximo_id}) adicionado.")
            self.proximo_id += 1
            print("\nFuncionário adicionado com sucesso!")
        except ValueError:
            print("\nSalário inválido. Por favor, digite um número.")

    def listar_funcionarios(self):
        #Módulo de Relatórios: Lista todos os funcionários cadastrados.
        print("\n--- Lista de Funcionários ---")
        if not self.banco_de_dados:
            print("Nenhum funcionário cadastrado.")
            return

        for funcionario in self.banco_de_dados:
            print(funcionario)

    def _buscar_funcionario_por_id(self, id_busca):
        #Método privado para buscar um funcionário por ID.
        #Retorna o objeto Funcionario ou None se não encontrado.
        for funcionario in self.banco_de_dados:
            if funcionario.id == id_busca:
                return funcionario
        return None

    def atualizar_funcionario(self):
        #Módulo de Cadastro: Atualiza as informações de um funcionário existente.
        print("\n--- Atualizar Informações de Funcionário ---")
        id_str = input("Digite o ID do funcionário para atualizar: ")

        try:
            id_atualizar = int(id_str)
            funcionario_encontrado = self._buscar_funcionario_por_id(id_atualizar)

            if funcionario_encontrado:
                print(f"\nDetalhes atuais de {funcionario_encontrado.nome}:")
                print(f"1. Nome: {funcionario_encontrado.nome}")
                print(f"2. Cargo: {funcionario_encontrado.cargo}")
                print(f"3. Salário: {funcionario_encontrado.salario}")
                print(f"4. Horário: {funcionario_encontrado.horario}")
                print(f"5. Telefone: {funcionario_encontrado.telefone}")
                print(f"6. Email: {funcionario_encontrado.email}")

                campo = input("Qual campo deseja atualizar (1-6)? ")

                if campo == '1':
                    novo_nome = input("Digite o novo nome: ")
                    self._registrar_log(
                        f"Nome do funcionário (ID: {id_atualizar}) alterado de '{funcionario_encontrado.nome}' para '{novo_nome}'.")
                    funcionario_encontrado.nome = novo_nome
                elif campo == '2':
                    novo_cargo = input("Digite o novo cargo: ")
                    self._registrar_log(
                        f"Cargo do funcionário (ID: {id_atualizar}) alterado de '{funcionario_encontrado.cargo}' para '{novo_cargo}'.")
                    funcionario_encontrado.cargo = novo_cargo
                elif campo == '3':
                    novo_salario_str = input("Digite o novo salário: ")
                    try:
                        novo_salario = float(novo_salario_str)
                        self._registrar_log(
                            f"Salário do funcionário (ID: {id_atualizar}) alterado de R${funcionario_encontrado.salario:.2f} para R${novo_salario:.2f}.")
                        funcionario_encontrado.salario = novo_salario
                    except ValueError:
                        print("\nSalário inválido. Operação cancelada.")
                        return
                elif campo == '4':
                    novo_horario = input("Digite o novo horário: ")
                    self._registrar_log(
                        f"Horário do funcionário (ID: {id_atualizar}) alterado de '{funcionario_encontrado.horario}' para '{novo_horario}'.")
                    funcionario_encontrado.horario = novo_horario
                elif campo == '5':
                    novo_telefone = input("Digite o novo telefone: ")
                    self._registrar_log(
                        f"Telefone do funcionário (ID: {id_atualizar}) alterado de '{funcionario_encontrado.telefone}' para '{novo_telefone}'.")
                    funcionario_encontrado.telefone = novo_telefone
                elif campo == '6':
                    novo_email = input("Digite o novo email: ")
                    self._registrar_log(
                        f"Email do funcionário (ID: {id_atualizar}) alterado de '{funcionario_encontrado.email}' para '{novo_email}'.")
                    funcionario_encontrado.email = novo_email
                else:
                    print("\nOpção de campo inválida.")
                    return

                print("\nFuncionário atualizado com sucesso!")
            else:
                print("\nFuncionário não encontrado com este ID.")
        except ValueError:
            print("\nID inválido. Por favor, digite um número.")

    def deletar_funcionario(self):
        #Módulo de Cadastro: Deleta um funcionário do sistema.
        print("\n--- Deletar Funcionário ---")
        id_str = input("Digite o ID do funcionário para deletar: ")

        try:
            id_deletar = int(id_str)
            funcionario_encontrado = self._buscar_funcionario_por_id(id_deletar)

            if funcionario_encontrado:
                self.banco_de_dados.remove(funcionario_encontrado)
                self._registrar_log(f"Funcionário '{funcionario_encontrado.nome}' (ID: {id_deletar}) deletado.")
                print(f"\n✅ Funcionário com ID {id_deletar} deletado com sucesso.")
            else:
                print("\nFuncionário não encontrado com este ID.")
        except ValueError:
            print("\nID inválido. Por favor, digite um número.")

    def processar_folha_pagamento(self):
        #Módulo de Folha de Pagamento: Calcula o valor total da folha.
        print("\n--- Processar Folha de Pagamento ---")
        if not self.banco_de_dados:
            print("Nenhum funcionário para calcular a folha.")
            return

        salario_total = sum(f.salario for f in self.banco_de_dados)
        self._registrar_log("Folha de pagamento processada.")
        print(f"\nFolha de pagamento processada com sucesso!")
        print(f"Salário total a ser pago: R$ {salario_total:.2f}")

    def visualizar_logs(self):
        #Módulo de Auditoria e Logs: Exibe o histórico de alterações.
        print("\n--- Histórico de Logs ---")
        if not self.log_auditoria:
            print("Nenhum log registrado.")
            return

        for log in self.log_auditoria:
            print(log)

def menu_principal():
    #Exibe o menu de opções para o usuário.
    print("\n============================================")
    print("  CliniRH - Sistema de Gestão de Funcionários")
    print("============================================")
    print("1. Adicionar Funcionário")
    print("2. Atualizar Funcionário")
    print("3. Deletar Funcionário")
    print("4. Listar Funcionários")
    print("5. Processar Folha de Pagamento")
    print("6. Visualizar Logs de Auditoria")
    print("7. Sair")
    return input("Escolha uma opção: ")


def main():
    #Função principal que executa o sistema.
    sistema = SistemaGestaoFuncionarios()
    while True:
        escolha = menu_principal()
        if escolha == '1':
            sistema.adicionar_funcionario()
        elif escolha == '2':
            sistema.atualizar_funcionario()
        elif escolha == '3':
            sistema.deletar_funcionario()
        elif escolha == '4':
            sistema.listar_funcionarios()
        elif escolha == '5':
            sistema.processar_folha_pagamento()
        elif escolha == '6':
            sistema.visualizar_logs()
        elif escolha == '7':
            print("\nSaindo do sistema. Até logo!")
            break
        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
