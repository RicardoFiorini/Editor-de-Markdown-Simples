import sys
import markdown2
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, 
                             QTextEdit, QTextBrowser, QSplitter)
from PyQt5.QtCore import Qt

class MarkdownEditor(QMainWindow):
    """
    Janela principal do Editor de Markdown.
    
    Herda de QMainWindow para ter uma estrutura de janela padrão 
    (embora aqui estejamos usando QWidget como central).
    """
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # Configurações da janela principal
        self.setWindowTitle('Editor de Markdown Simples (PyQt5 + markdown2)')
        self.setGeometry(100, 100, 1200, 800)  # (x, y, largura, altura)

        # 1. O QSplitter é o container principal que divide a tela
        # em duas seções redimensionáveis.
        splitter = QSplitter(Qt.Horizontal, self)

        # 2. Janela da Esquerda: QTextEdit
        # Usamos QTextEdit porque ele é feito para entrada de texto (digitação).
        self.markdown_input = QTextEdit(self)
        self.markdown_input.setPlaceholderText("Digite seu Markdown aqui...")
        # Definir uma fonte monoespaçada melhora a experiência de edição
        self.markdown_input.setFontFamily("Courier")
        self.markdown_input.setFontPointSize(12)
        
        # 3. Janela da Direita: QTextBrowser
        # Usamos QTextBrowser (em vez de QWebView) porque ele é mais leve,
        # faz parte nativa do QtWidgets e é excelente para renderizar
        # o HTML simples que o Markdown gera.
        self.html_preview = QTextBrowser(self)
        self.html_preview.setOpenExternalLinks(True) # Para que links funcionem
        self.html_preview.setFontPointSize(12)

        # 4. Adicionar os widgets ao QSplitter
        splitter.addWidget(self.markdown_input)
        splitter.addWidget(self.html_preview)
        
        # Definir as proporções iniciais (50% para cada lado)
        total_width = self.width()
        splitter.setSizes([total_width // 2, total_width // 2])

        # 5. Definir o QSplitter como o widget central da janela
        # Para isso, usamos um QWidget genérico com um QHBoxLayout
        # para garantir que o splitter preencha toda a janela.
        central_widget = QWidget(self)
        layout = QHBoxLayout(central_widget)
        layout.addWidget(splitter)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # 6. A Mágica: Conectar o Sinal ao Slot
        # O sinal 'textChanged' do QTextEdit é emitido CADA VEZ que o
        # texto é alterado (digitado, colado, deletado).
        # Nós o conectamos ao nosso método (slot) 'update_preview'.
        self.markdown_input.textChanged.connect(self.update_preview)

        # Adicionar um texto inicial para demonstrar
        self.add_initial_text()
        self.update_preview() # Renderizar o texto inicial

    def update_preview(self):
        """
        Este é o "Slot" que é chamado sempre que o texto de entrada muda.
        """
        # Pega o texto completo da janela de entrada
        markdown_text = self.markdown_input.toPlainText()
        
        # Converte o texto Markdown em HTML usando a biblioteca markdown2
        # Usamos 'extras' para habilitar recursos comuns como tabelas e blocos de código
        html_output = markdown2.markdown(
            markdown_text, 
            extras=["fenced-code-blocks", "tables", "cuddled-lists", "code-friendly"]
        )
        
        # Define o HTML resultante na janela de visualização (QTextBrowser)
        self.html_preview.setHtml(html_output)

    def add_initial_text(self):
        initial_text = """# Bem-vindo ao Editor Markdown!

Este é um editor de Markdown simples feito com PyQt5.

## Funcionalidades

* Renderização em tempo real.
* Suporte a *itálico*, **negrito** e `código inline`.

### Lista de Tarefas
- [x] Criar a interface
- [x] Conectar o sinal `textChanged`
- [ ] Adicionar mais recursos (como salvar arquivos)

### Bloco de Código (Python)

```python
def hello_world():
    print("Olá, PyQt5!")

hello_world() """