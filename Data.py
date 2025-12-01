class Data:
    def __init__(self, dia, mes, ano):
         #Aqui entra a correção de data e depois assimilação de valores.

        if self.ano >= 9999 or self.ano <= 2020:
            print("Ano incorreto.")
            return
        else:
            print("Ano coerente. Continuando...")
            ano = self.ano

            if self.dia <= 0 or self.dia >= 32: #se mês menor ou igual a zero INCORRETO!!
                print("dia" + self.dia + "inválido!")
                return

            else:
                print("Dia correto, até então...")

                if self.mes == 2: # Senão, mês é igual a 2?

                    if self.data >= 28: # Se sim, e data maior que 28 >> INCORRETO
                        print("O mês de fevereiro não contém mais de 28 dias!")
                        return

                    else:   #Senão, dia correto.
                        print("Dia correto")
                        dia = self.dia

                elif self.mes <= 0 or self.mes >= 13: #Se mês diferente de qualquer numero entre 1 e 12 >> Incorreto.
                    print("Mês" + self.mes + "incorreto")
                    return

                else: print("Mês correto!")
                mes = self.mes
    print("Data descrita: dia: {dia} / mes: {mes} / ano: {ano}")