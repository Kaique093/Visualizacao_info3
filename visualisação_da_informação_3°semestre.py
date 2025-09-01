import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="whitegrid")
# ========== Gráfico 1 ==========
countries = ["China", "Estados Unidos", "Índia", "Japão", "Brasil"]
e_waste = [11.1, 7.6, 3.2, 2.5, 2.3]
plt.figure(figsize=(8, 6))
sns.barplot(x=e_waste, y=countries, hue=countries, palette="viridis", dodge=False, legend=False)
plt.title("Geração de Lixo Eletrônico por País (2022)", fontsize=14)
plt.xlabel("Milhões de Toneladas (Mt)")
plt.ylabel("Países")
plt.tight_layout()
plt.savefig("grafico1_e_lixo_por_pais.png")
plt.show()
# ========== Gráfico 2 ==========
types = [
"Pequenos Equipamentos",
"Grandes Equipamentos",
"Equip. de Troca Térmica",
"Telas e Monitores",
"Lâmpadas",
"Equip. TI Pequenos"
]
percentages = [34, 24, 17, 13, 7, 5]
plt.figure(figsize=(8, 8))
plt.pie(percentages, labels=types, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
plt.title("Proporção dos Tipos de Lixo Eletrônico (2022)", fontsize=14)
plt.axis('equal')
plt.tight_layout()
plt.savefig("grafico2_tipos_e_lixo.png")
plt.show()
# ========== Gráfico 3 ==========
years = [2010, 2015, 2019, 2022]
global_e_waste = [33.8, 44.4, 53.6, 62.0]
plt.figure(figsize=(8, 6))
sns.lineplot(x=years, y=global_e_waste, marker='o', color="red")
plt.title("Crescimento Global de Lixo Eletrônico (2010-2022)", fontsize=14)
plt.xlabel("Ano")
plt.ylabel("Milhões de Toneladas (Mt)")
plt.tight_layout()
plt.savefig("grafico3_crescimento_global.png")
plt.show()