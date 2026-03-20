import tkinter as tk

janela = tk.Tk()
janela.title('Calculadora')
janela.geometry('300x400')
janela.configure(bg='#f5d0fe')

entrada1 = tk.Entry(janela, font=('Arial', 12), justify='center')
entrada1.pack(pady=5)

entrada2 = tk.Entry(janela, font=('Arial', 12), justify='center')
entrada2.pack(pady=5)


def somar():
    n1 = float(entrada1.get())
    n2 = float(entrada2.get())
    resultado.config(text='Soma:' + str(n1 + n2))


def subtrair():
    n1 = float(entrada1.get())
    n2 = float(entrada2.get())
    resultado.config(text='Subtração:' + str(n1 - n2))


def mutiplicar():
    n1 = float(entrada1.get())
    n2 = float(entrada2.get())
    resultado.config(text='Mutiplicação:' + str(n1*n2))


def dividir():
    n1 = float(entrada1.get())
    n2 = float(entrada2.get())
    if n2 != 0:
        resultado.config(text='Divisão:' + str(n1/n2))
    else:
        resultado.config(text='Erro: divisão por zero')


frame_botoes = tk.Frame(janela, bg='#f5d0fe')
frame_botoes.pack(pady=10)

tk.Button(frame_botoes, text='+', command=somar, width=5,
          height=2).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame_botoes, text='-', command=subtrair, width=5,
          height=2).grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame_botoes, text='x', command=mutiplicar, width=5,
          height=2).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame_botoes, text='÷', command=dividir, width=5,
          height=2).grid(row=1, column=1, padx=5, pady=5)

resultado = tk.Label(janela, text='Resultado:', bg='#f5d0fe',
                     fg='#6b21a8', font=('Arial', 14, 'bold'))
resultado.pack(pady=10)

janela.mainloop()
