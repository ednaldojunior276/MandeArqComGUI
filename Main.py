import customtkinter

customtkinter.set_appearance_mode("ligth")
customtkinter.set_default_color_theme("dark-blue")

janela = customtkinter.CTk()
janela.geometry("600x120")

def Processar():
    #Pega o caminho do arquivo
    origem = caminho.get()
   
    with open(origem, mode = 'r') as Origemarquivo:
        cont = Origemarquivo.read()

    with open('Arquivo.csv', mode = 'w') as Destino:
        Destino.write(cont.replace(",",";"))

nome = customtkinter.CTkLabel(janela, text = "Informe o caminho do arquivo")
nome.pack(padx=5, pady=5, anchor="w" )

caminho = customtkinter.CTkEntry(janela, width=500, height=30)
caminho.pack(padx=5,pady=5, anchor="w")

botao = customtkinter.CTkButton(janela, text="Enviar", command=Processar)
botao.pack(padx=5, pady=5, anchor="w")


janela.mainloop()

