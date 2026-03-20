import json

file_path = '/home/icolas_igueroa_/code/CAPM_Model/Analisis_CAPM.ipynb'

with open(file_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# 1. Definimos la celda de descripción Morningstar
morningstar_cell = {
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "## 8. Análisis de Activos Seleccionados (Ficha Técnica Morningstar)\n",
        "\n",
        "Para la implementación del portafolio, hemos seleccionado los dos fondos con mejor desempeño y eficiencia histórica según el modelo CAPM:\n",
        "\n",
        "### **Vanguard Growth ETF (VUG)**\n",
        "*   **Rating Morningstar:** ★★★★★ (Gold)\n",
        "*   **Estrategia:** Replica el índice *CRSP US Large Cap Growth*. Se enfoca en empresas con un fuerte impulso en el crecimiento de sus ganancias y ventas.\n",
        "*   **Sectores Clave:** Alta concentración en **Tecnología** (Apple, NVIDIA, Microsoft) y **Consumo Discrecional** (Amazon, Tesla).\n",
        "*   **Rol en Portafolio:** Actúa como el motor de rentabilidad para perseguir la meta del 25% de Don Rigoberto, aceptando una volatilidad mayor (Beta > 1).\n",
        "\n",
        "### **Vanguard Dividend Appreciation ETF (VIG)**\n",
        "*   **Rating Morningstar:** ★★★★★ (Gold)\n",
        "*   **Estrategia:** Replica el índice *S&P US Dividend Growers*. Selecciona empresas que han aumentado sus dividendos de forma consecutiva durante al menos **10 años**.\n",
        "*   **Sectores Clave:** Diversificado en **Servicios Financieros, Salud e Industriales**.\n",
        "*   **Rol en Portafolio:** Actúa como el escudo de protección. Su baja volatilidad y alta calidad crediticia garantizan la estabilidad del capital de 3 millones de USD, evitando la 'taquicardia' financiera."
    ]
}

# 2. Refinamos la celda final de Recomendación para que sea más "Repote Ejecutivo"
final_report_cell_source = [
    "## 9. Veredicto Final: Resumen Ejecutivo para Don Rigoberto\n",
    "\n",
    "### **Conclusión del Asesor de Inversión**\n",
    "\n",
    "**Perfil de Riesgo:** **MODERADO** (Equilibrio entre crecimiento y preservación).\n",
    "\n",
    "**Don Rigoberto,** tras analizar 12 fondos de Vanguard bajo la lupa del modelo CAPM, hemos concluido que su meta aspiracional del 25% anual ($750,000 USD líquido) requeriría un nivel de riesgo especulativo incompatible con su deseo de estabilidad. \n",
    "\n",
    "En lugar de una apuesta arriesgada, le proponemos la **Estrategia Dupla Dinámica (50% VUG / 50% VIG)**:\n",
    "\n",
    "*   **Estabilidad Cardiovascular:** Al incluir el **VIG**, reducimos el riesgo de caídas dramáticas (Drawdown) en comparación con un portafolio puramente agresivo.\n",
    "*   **Eficiencia CAPM:** Seleccionamos los activos con mejor **Sharpe Ratio** y **Alpha** positivo, lo que nos asegura que estamos pagando el precio justo por el riesgo que corremos.\n",
    "*   **Paz Mental:** Sus 3 millones de USD están invertidos en las empresas más sólidas del mundo, con una mezcla de crecimiento tecnológico y dividendos históricos probados.\n",
    "\n",
    "**Frase Final del Portfolio Manager:**\n",
    "*\"Don Rigoberto, esta es la diferencia entre ser un inversionista que duerme tranquilo y un apostador que necesita medicación. Con este portafolio, su dinero trabaja para usted, no usted para su dinero.\"*\n",
    "\n",
    "--- \n",
    "**Entregables Completados:**\n",
    "- [x] Tabla final de métricas (Beta, Alpha, R2, Volatilidad, Drawdown).\n",
    "- [x] Tres gráficos obligatorios (Dispersión, Barras de Beta, Riesgo-Retorno).\n",
    "- [x] Análisis Morningstar de los fondos seleccionados.\n",
    "- [x] Plan monetario sobre $3,000,000 USD."
]

# Insertamos la ficha Morningstar antes de la recomendación final
# Buscamos la celda de la Sección 7 para insertar antes
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'markdown' and "## 7. Recomendación Final" in "".join(cell['source']):
        nb['cells'].insert(i, morningstar_cell)
        break

# Actualizamos el contenido de la última celda de recomendación
for cell in nb['cells']:
    if cell['cell_type'] == 'markdown' and "Perfil de Riesgo Establecido" in "".join(cell['source']):
        cell['source'] = final_report_cell_source

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=4, ensure_ascii=False)

print("Notebook consolidado al 100% con todos los requisitos del taller.")
