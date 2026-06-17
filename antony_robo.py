class Antony:
    def __init__(self, nome="Antony"):
        self.nome = nome

    def falar(self, mensagem):
        print(f"{self.nome}: {mensagem}")

    def responder(self, entrada):
        entrada = entrada.lower()

        if entrada in ["oi", "olá", "opa"]:
            self.falar("Olá! Como posso ajudar?")

        elif "seu nome" in entrada:
            self.falar(f"Meu nome é {self.nome}.")

        elif "tudo bem" in entrada:
            self.falar("Estou funcionando perfeitamente!")

        elif "+" in entrada:
            try:
                partes = entrada.split("+")
                resultado = float(partes[0]) + float(partes[1])
                self.falar(f"O resultado é {resultado}")
            except:
                self.falar("Não consegui calcular.")

        elif "-" in entrada:
            try:
                partes = entrada.split("-")
                resultado = float(partes[0]) - float(partes[1])
                self.falar(f"O resultado é {resultado}")
            except:
                self.falar("Erro no cálculo.")

        elif "*" in entrada:
            try:
                partes = entrada.split("*")
                resultado = float(partes[0]) * float(partes[1])
                self.falar(f"O resultado é {resultado}")
            except:
                self.falar("Erro no cálculo.")

        elif "/" in entrada:
            try:
                partes = entrada.split("/")
                resultado = float(partes[0]) / float(partes[1])
                self.falar(f"O resultado é {resultado}")
            except:
                self.falar("Erro no cálculo.")

        elif entrada == "sair":
            self.falar("Encerrando... até mais!")
            return False

        else:
            self.falar("Não entendi, mas estou aprendendo!")

        return True


if __name__ == "__main__":
    bot = Antony()

    while True:
        user_input = input("Você: ")
        continuar = bot.responder(user_input)
        if not continuar:
            break
