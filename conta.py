class conta_bancaria:
    def __init__(self, titular, saldo_inicial=0.0):
        self.titular = titular
        self.saldo = saldo_inicial # saldo inicia em 0
    def exibir_saldo(self):
        print(f"titular: {self.titular} | Saldo: R$ {self.saldo}.")
# Usuario
conta1 = conta_bancaria("Pedro Cristian",15000)
conta2 = conta_bancaria("Ariel Nunes",15000)

# Exibir usuario e saldo
conta1.exibir_saldo()
conta2.exibir_saldo()

