# Proyecto: Taller CAPM - Guerra Vanguard (Invertir sin Taquicardia)

Este proyecto realiza un análisis de activos financieros utilizando el modelo **CAPM (Capital Asset Pricing Model)** para recomendar fondos de inversión de Vanguard, basado en el perfil de riesgo de un cliente.

## 📋 Descripción del Taller
El objetivo es seleccionar uno o dos fondos/ETFs de Vanguard para un cliente con 3 millones de USD que busca un retorno del 25% anual, minimizando la volatilidad y los drawdowns.

### Activos Analizados (12 ETFs):
- **Core:** VTI, VOO
- **Estilos:** VUG (Crecimiento), VTV (Valor), VYM (Dividendos), VIG (Dividend Appreciation)
- **Sectores/Otros:** VNQ (REITs), VB (Small-Cap), VCR (Consumer Discretionary)
- **Internacional:** VEA, VWO
- **Renta Fija:** BND

## 🛠️ Estructura del Proyecto
- `Analisis_CAPM.ipynb`: Notebook principal con las 6 fases del análisis completas.
- `requirements.txt`: Lista de librerías necesarias.
- `venv/`: Entorno virtual de Python.
- `TallerDefi1CAPM-3.pdf`: Enunciado original del taller.

## 🚀 Pasos para ejecutar
1. **Activar el entorno virtual:**
   ```bash
   source venv/bin/activate
   ```
2. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Abrir el Notebook:**
   ```bash
   jupyter notebook Analisis_CAPM.ipynb
   ```
4. **Ejecutar todas las celdas** para regenerar los cálculos y gráficas con datos actualizados.

## 📊 Fases Implementadas
- [x] **Fase 1:** Configuración y descarga de datos (Yahoo Finance).
- [x] **Fase 2:** Cálculo de retornos logarítmicos y excesos de retorno.
- [x] **Fase 3:** Regresiones CAPM (obtención de Alpha, Beta y R²).
- [x] **Fase 4:** Cálculo de Volatilidad Anual y Máximo Drawdown.
- [x] **Fase 5:** Visualizaciones avanzadas (Comparativa de regresiones, Betas y Mapa de Eficiencia).
- [x] **Fase 6:** Estrategia monetaria (3M USD) y recomendación para perfil **Moderado**.

## 💡 Estrategia Seleccionada
Para cumplir con los objetivos de Don Rigoberto, se ha diseñado un portafolio equilibrado:
*   **Perfil:** Moderado.
*   **Activos:** 50% **VUG** (Motor de Crecimiento) y 50% **VIG** (Escudo de Dividendos).
*   **Análisis Monetario:** Los cálculos se han aterrizado a los 3 millones de USD para mostrar rendimientos esperados y riesgos máximos en cifras reales.

---
**Curso:** Valoración de Activos  
**Institución:** Universidad Externado de Colombia  
**Estudiante:** Nicolas Figueroa  
**Año:** 2026
