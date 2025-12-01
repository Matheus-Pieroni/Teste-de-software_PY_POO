class Data:
    def __init__(self, dia, mes, ano):
        # Conversão para inteiro
        try:
            self.dia = int(dia)
            self.mes = int(mes)
            self.ano = int(ano)
        except ValueError:
            print("Erro: Dia, mês e ano devem ser números!")
            return

        # Aqui entra a correção de data e depois assimilação de valores.
        if self.ano >= 9999 or self.ano <= 2020:
            print(f"Ano {self.ano} incorreto.")
            return
        else:
            print("Ano coerente. Continuando...")

            if self.dia <= 0 or self.dia >= 32:  # se dia menor ou igual a zero INCORRETO!!
                print(f"Dia {self.dia} inválido!")
                return

            else:
                print("Dia correto, até então...")

                if self.mes == 2:  # Se mês é igual a 2?
                    if self.dia >= 29:  # Se sim, e dia maior ou igual a 29 >> INCORRETO
                        print("O mês de fevereiro não contém mais de 28 dias!")
                        return
                    else:  # Senão, dia correto.
                        print("Dia correto")

                elif self.mes <= 0 or self.mes >= 13:  # Se mês diferente de qualquer numero entre 1 e 12 >> Incorreto.
                    print(f"Mês {self.mes} incorreto")
                    return

                else:
                    print("Mês correto!")

        print(f"Data descrita: dia: {self.dia} / mes: {self.mes} / ano: {self.ano}")





print("Insira uma data!")

print("Primeiro o dia!")
dia = input()

print("Agora o mês!")
mes = input()

print("E finalmente o ano!")
ano = input()

data = Data(dia, mes, ano)