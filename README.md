# 📊 Análise de Histogramas e Equalização de Imagem com OpenCV

Este projeto demonstra como **carregar uma imagem, analisar seus histogramas de cores (RGB e escala de cinza) e aplicar equalização de histograma** para realçar o contraste.  

## 🚀 Tecnologias Utilizadas
- [Python 3](https://www.python.org/)  
- [OpenCV](https://opencv.org/) (`cv2`)  
- [NumPy](https://numpy.org/)  
- [Matplotlib](https://matplotlib.org/)  

## 📌 Funcionalidades
1. **Carregamento da Imagem**  
   - Lê uma imagem do disco (`1mes.jpeg`).  
   - Valida se a imagem foi carregada corretamente.  

2. **Histograma RGB**  
   - Gera os histogramas dos canais **vermelho, verde e azul**.  

3. **Histograma em Escala de Cinza**  
   - Converte a imagem para escala de cinza e plota seu histograma.  

4. **Equalização de Histograma**  
   - Aplica `cv2.equalizeHist()` para melhorar o contraste da imagem.  
   - Compara o histograma original com o equalizado.  

5. **Visualização dos Resultados**  
   - Mostra os histogramas e as imagens (antes e depois da equalização).  

## 📷 Exemplos de Saída
- Histograma RGB  
- Histograma em tons de cinza  
- Comparação de histogramas (original vs equalizado)  
- Imagem original vs imagem equalizada  

## 📂 Estrutura do Código
```bash
.
├── 1mes.jpeg        # Imagem de entrada (substitua pela sua própria imagem)
├── Histograma.py        # Código Python principal
└── README.md        # Documentação do projeto
```

## ▶️ Como Executar
1. Clone ou baixe o repositório.  
2. Instale as dependências necessárias:  
   ```bash
   pip install opencv-python numpy matplotlib
   ```
3. Execute o script:  
   ```bash
   python script.py
   ```

## 📖 Referências
- [Documentação OpenCV - Histograms](https://docs.opencv.org/4.x/d1/db7/tutorial_py_histogram_begins.html)  
- [Equalização de Histograma - OpenCV](https://docs.opencv.org/4.x/d4/d1b/tutorial_histogram_equalization.html)  
