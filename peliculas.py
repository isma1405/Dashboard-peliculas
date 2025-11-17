import matplotlib.pyplot as plt

# Datos
peliculas = ['Inception', 'Interstellar', 'Matrix', 'Avatar', 'Titanic', 'Harry Potter']
valoraciones1 = [9, 8.5, 8, 7.5, 7, 2]
valoraciones2 = [8.2, 7.9, 7.5, 7.8, 7.3, 4]

# Crear gráfico de barras
plt.figure(figsize=(8, 5))
plt.plot(peliculas, valoraciones1, color='orange', label='Usuario A', marker='o')
plt.plot(peliculas, valoraciones2, color='green', label='Usuario B', marker='x')
# Personalización
plt.title('Valoración de películas favoritas')
plt.xlabel('Películas')
plt.ylabel('Puntuación')
plt.ylim(0, 10)
plt.grid(True)
plt.tight_layout()

# Guardar imagen
plt.savefig('grafico_peliculas.png')
plt.close()

print("✅ ¡Gráfico creado!")