import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("1mes.jpeg")

if img is None:
    raise ValueError("Erro ao carregar imagem! Verifique o caminho ou URL.")

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(12, 6))
colors = ('r', 'g', 'b')
for i, col in enumerate(colors):
    hist = cv2.calcHist([img_rgb], [i], None, [256], [0, 256])
    plt.plot(hist, color=col)
    plt.xlim([0, 256])
plt.title("Histograma RGB")
plt.xlabel("Intensidade")
plt.ylabel("Quantidade de Pixels")
plt.show()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(6, 4))
plt.hist(gray.ravel(), 256, [0, 256], color='gray')
plt.title("Histograma em Escala de Cinza")
plt.xlabel("Intensidade")
plt.ylabel("Quantidade de Pixels")
plt.show()

gray_eq = cv2.equalizeHist(gray)

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.hist(gray.ravel(), 256, [0, 256], color='gray')
plt.title("Histograma Original")

plt.subplot(1, 2, 2)
plt.hist(gray_eq.ravel(), 256, [0, 256], color='gray')
plt.title("Histograma Equalizado")

plt.show()

plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.imshow(gray, cmap='gray')
plt.title("Imagem Original (Cinza)")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(gray_eq, cmap='gray')
plt.title("Imagem Equalizada")
plt.axis("off")

plt.show()
