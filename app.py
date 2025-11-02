import tkinter as tk
from tkinter import ttk

class Cronometro:
    def __init__(self, root):
        self.root = root
        self.root.title("Cronômetro de Contagem Regressiva")
        
        # Esconder a janela primeiro
        self.root.withdraw()
        
        self.root.geometry("400x250")
        self.root.resizable(False, False)
        self.root.configure(bg="#282c34")
        
        # Configuração para reduzir flickering
        self.root.configure(highlightthickness=0, bd=0)
        
        # Configuração de estilo
        self.estilo = ttk.Style()
        self.estilo.theme_use('clam')
        self.estilo.configure("TLabel", 
                            font=("Segoe UI", 40, "bold"), 
                            background="#282c34", 
                            foreground="#61dafb",
                            relief="flat",
                            borderwidth=0)
        self.estilo.configure("TButton", 
                            font=("Segoe UI Semibold", 12), 
                            padding=10, 
                            background="#61dafb", 
                            foreground="#282c34", 
                            borderwidth=0,
                            focuscolor="none")
        self.estilo.map("TButton", 
                      background=[('active', '#21a1f1'), ('pressed', '#1e8cc7')])
        
        # Variáveis do cronômetro
        self.tempo_total = 90 * 60
        self.tempo_restante = self.tempo_total
        self.rodando = False
        self.job_id = None  # Para controlar o agendamento
        self.ultimo_texto = ""  # Cache do último texto exibido
        
        # Interface
        self.criar_interface()
        self.centralizar_janela()
        
        # Mostrar a janela apenas depois de centralizada
        self.root.deiconify()
        
        # Primeira atualização
        self.atualizar_display()
    
    def criar_interface(self):
        # Label do tempo com configurações anti-flicker
        self.label_tempo = ttk.Label(self.root, 
                                   text=self.formatar_tempo(self.tempo_restante), 
                                   style="TLabel")
        self.label_tempo.pack(pady=20)
        
        # Frame dos botões
        self.frame_botoes = tk.Frame(self.root, 
                                   background="#282c34", 
                                   highlightthickness=0, 
                                   bd=0)
        self.frame_botoes.pack(pady=10)
        
        # Botões
        self.botao_iniciar = ttk.Button(self.frame_botoes, 
                                      text="Iniciar", 
                                      command=self.iniciar_cronometro, 
                                      cursor="hand2")
        self.botao_iniciar.pack(side=tk.LEFT, padx=10)
        
        self.botao_pausar = ttk.Button(self.frame_botoes, 
                                     text="Pausar", 
                                     command=self.pausar_cronometro, 
                                     cursor="hand2", 
                                     state=tk.DISABLED)
        self.botao_pausar.pack(side=tk.LEFT, padx=10)
        
        self.botao_resetar = ttk.Button(self.frame_botoes, 
                                      text="Resetar", 
                                      command=self.resetar_cronometro, 
                                      cursor="hand2")
        self.botao_resetar.pack(side=tk.LEFT, padx=10)
    
    def centralizar_janela(self):
        # Calcular posição antes de mostrar a janela
        largura_janela = 400
        altura_janela = 250
        largura_tela = self.root.winfo_screenwidth()
        altura_tela = self.root.winfo_screenheight()
        pos_x = (largura_tela // 2) - (largura_janela // 2)
        pos_y = (altura_tela // 2) - (altura_janela // 2)
        self.root.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")
    
    def iniciar_cronometro(self):
        if not self.rodando:
            self.rodando = True
            self.botao_iniciar.config(state=tk.DISABLED)
            self.botao_pausar.config(state=tk.NORMAL)
            self.atualizar_cronometro()
    
    def pausar_cronometro(self):
        if self.rodando:
            self.rodando = False
            if self.job_id:
                self.root.after_cancel(self.job_id)
                self.job_id = None
            self.botao_iniciar.config(state=tk.NORMAL)
            self.botao_pausar.config(state=tk.DISABLED)
    
    def resetar_cronometro(self):
        self.rodando = False
        if self.job_id:
            self.root.after_cancel(self.job_id)
            self.job_id = None
        self.tempo_restante = self.tempo_total
        self.atualizar_display()
        self.botao_iniciar.config(state=tk.NORMAL)
        self.botao_pausar.config(state=tk.DISABLED)
    
    def atualizar_cronometro(self):
        if self.rodando:
            self.tempo_restante -= 1
            
            if self.tempo_restante < 0:
                self.rodando = False
                self.tempo_esgotado()
            else:
                self.atualizar_display()
                # Agenda a próxima atualização
                self.job_id = self.root.after(1000, self.atualizar_cronometro)
    
    def tempo_esgotado(self):
        """Trata o fim do cronômetro de forma suave"""
        self.label_tempo.config(text="Tempo esgotado!", foreground="#ff6b6b")
        self.botao_iniciar.config(state=tk.NORMAL)
        self.botao_pausar.config(state=tk.DISABLED)
        
        # Efeito de piscar suave para indicar fim
        self.piscar_fim(5)
    
    def piscar_fim(self, vezes):
        """Efeito de piscar suave quando o tempo acaba"""
        if vezes > 0:
            cor_atual = self.label_tempo.cget("foreground")
            nova_cor = "#ff6b6b" if cor_atual == "#61dafb" else "#61dafb"
            self.label_tempo.config(foreground=nova_cor)
            self.root.after(300, lambda: self.piscar_fim(vezes - 1))
        else:
            self.label_tempo.config(foreground="#ff6b6b")
    
    def atualizar_display(self):
        """Atualiza o display apenas se o texto mudou"""
        novo_texto = self.formatar_tempo(self.tempo_restante)
        if novo_texto != self.ultimo_texto:
            self.label_tempo.config(text=novo_texto, foreground="#61dafb")
            self.ultimo_texto = novo_texto
    
    def formatar_tempo(self, segundos):
        """Formata o tempo em HH:MM:SS"""
        if segundos < 0:
            return "00:00:00"
        
        minutos, segundos = divmod(segundos, 60)
        horas, minutos = divmod(minutos, 60)
        return "{:02d}:{:02d}:{:02d}".format(horas, minutos, segundos)

if __name__ == "__main__":
    root = tk.Tk()
    
    # Configurações globais para reduzir flickering
    root.configure(bg="#282c34")
    
    # Cria a aplicação
    app = Cronometro(root)
    
    # Inicia o loop principal
    root.mainloop()