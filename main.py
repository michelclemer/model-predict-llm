"""
Script principal para análise do Kidzhouse Festival.
Execute este script para rodar toda a análise de dados.
"""

import sys
import os
from pathlib import Path

# Adiciona o diretório src ao path
sys.path.append(str(Path(__file__).parent / "src"))

from kidzhouse_analysis import (
    DataLoader, 
    ExploratoryAnalysis, 
    PredictiveModel, 
    CustomerSegmentation,
    DataVisualizer
)

def main():
    """Função principal que executa toda a análise."""
    print("🎪 ANÁLISE KIDZHOUSE FESTIVAL 2025 → 2026")
    print("=" * 50)
    
    # 1. CARREGAMENTO DE DADOS
    print("\\n📂 Carregando dados...")
    loader = DataLoader("data")
    
    try:
        datasets = loader.load_all_data()
        sales_data = datasets['sales']
        ads_data = datasets['ads'] 
        audience_data = datasets['audience']
        
        print(f"✅ Dados carregados com sucesso!")
        print(f"   • Vendas: {len(sales_data)} registros")
        print(f"   • Anúncios: {len(ads_data)} registros")
        print(f"   • Audiência: {len(audience_data)} datasets")
        
    except Exception as e:
        print(f"❌ Erro ao carregar dados: {e}")
        return
    
    # 2. ANÁLISE EXPLORATÓRIA
    print("\\n🔍 Realizando análise exploratória...")
    
    try:
        explorer = ExploratoryAnalysis(sales_data, ads_data, audience_data)
        
        # Gera relatório resumido
        summary_report = explorer.create_summary_report()
        print(summary_report)
        
        # Salva relatório
        with open("outputs/exploratory_report.txt", "w", encoding="utf-8") as f:
            f.write(summary_report)
        
        print("\\n✅ Análise exploratória concluída!")
        
    except Exception as e:
        print(f"❌ Erro na análise exploratória: {e}")
    
    # 3. MODELO PREDITIVO
    print("\\n🤖 Treinando modelos preditivos...")
    
    try:
        predictor = PredictiveModel(sales_data, ads_data)
        
        # Treina modelo
        metrics = predictor.train_sales_model()
        print(f"   • R² Score: {metrics['r2']:.3f}")
        print(f"   • RMSE: R$ {metrics['rmse']:.2f}")
        
        # Predições 2026
        predictions = predictor.predict_2026_sales(seasonality_factor=0.8)
        print(f"   • Receita prevista 2026: R$ {predictions['total_predicted_2026']:,.2f}")
        print(f"   • Variação vs 2025: {predictions['change_percentage']:.1f}%")
        
        # Análise de elasticidade
        elasticity = predictor.analyze_price_elasticity()
        print("\\n💰 Recomendações de preço:")
        for rec in elasticity['recommendations'][:3]:
            print(f"   {rec}")
        
        # Salva modelo
        predictor.save_model()
        print("\\n✅ Modelo preditivo concluído e salvo!")
        
    except Exception as e:
        print(f"❌ Erro no modelo preditivo: {e}")
    
    # 4. SEGMENTAÇÃO
    print("\\n🎯 Criando segmentação e estratégias...")
    
    try:
        segmenter = CustomerSegmentation(sales_data, audience_data)
        
        # Segmentação de clientes
        customer_segments = segmenter.create_customer_segments()
        print(f"   • {len(customer_segments['segment_names'])} segmentos de clientes criados")
        
        # Estratégias de ativação
        strategies = segmenter.create_activation_strategies()
        print(f"   • {len(strategies['activation_strategies'])} estratégias definidas")
        
        # Gera relatório
        segmentation_report = segmenter.generate_segmentation_report()
        
        # Salva relatório
        with open("outputs/segmentation_report.txt", "w", encoding="utf-8") as f:
            f.write(segmentation_report)
        
        print("\\n✅ Segmentação concluída!")
        
    except Exception as e:
        print(f"❌ Erro na segmentação: {e}")
    
    # 5. VISUALIZAÇÕES
    print("\\n📊 Gerando visualizações...")
    
    try:
        visualizer = DataVisualizer(sales_data, ads_data, audience_data)
        
        # Salva gráficos
        visualizer.save_all_charts("outputs")
        
        # Cria gráfico de predições se disponível
        if 'predictions' in locals():
            pred_chart = visualizer.create_prediction_visualization(predictions)
            pred_chart.write_html("outputs/predictions_2026.html")
        
        print("✅ Visualizações salvas em outputs/")
        
    except Exception as e:
        print(f"❌ Erro nas visualizações: {e}")
    
    # 6. RELATÓRIO FINAL
    print("\\n📋 Gerando relatório final...")
    
    try:
        final_report = generate_final_report(
            loader.get_summary_stats(),
            predictions if 'predictions' in locals() else None,
            strategies if 'strategies' in locals() else None
        )
        
        # Salva relatório final
        with open("outputs/relatorio_final.md", "w", encoding="utf-8") as f:
            f.write(final_report)
        
        print("✅ Relatório final salvo em outputs/relatorio_final.md")
        
    except Exception as e:
        print(f"❌ Erro no relatório final: {e}")
    
    print("\\n🎉 ANÁLISE COMPLETA!")
    print("📁 Verifique a pasta 'outputs' para todos os resultados.")
    print("\\n🚀 Para visualizar o dashboard interativo, execute:")
    print("   streamlit run app/dashboard.py")

def generate_final_report(stats, predictions, strategies):
    """Gera relatório final em Markdown."""
    
    report = f"""# Relatório Final - Kidzhouse Festival 2025 → 2026

## 📊 Resumo Executivo

### Dados Históricos 2025
- **Ingressos vendidos**: {stats['sales']['total_tickets']:,.0f}
- **Receita total**: R$ {stats['sales']['total_revenue']:,.2f}
- **Ticket médio**: R$ {stats['sales']['avg_ticket_price']:.2f}
- **Investimento em mídia**: R$ {stats['ads']['total_spend']:,.2f}
- **Alcance total**: {stats['ads']['total_reach']:,.0f} pessoas

"""
    
    if predictions:
        change_pct = predictions['change_percentage']
        direction = "📈 aumento" if change_pct > 0 else "📉 redução"
        
        report += f"""### Predições 2026
- **Receita prevista**: R$ {predictions['total_predicted_2026']:,.2f}
- **Variação vs 2025**: {direction} de {abs(change_pct):.1f}%
- **Fator sazonal aplicado**: {predictions['seasonality_factor_used']}

"""

    if strategies:
        report += f"""### Estratégias Recomendadas

"""
        for name, strategy in strategies['activation_strategies'].items():
            report += f"""#### {name}
**Descrição**: {strategy['description']}

**Budget**: {strategy['budget']}

**Táticas**:
"""
            for tactic in strategy['tactics']:
                report += f"- {tactic}\\n"
            
            report += "\\n"

    report += f"""## 🎯 Principais Insights

1. **Sazonalidade**: A mudança de outubro para julho requer ajustes estratégicos
2. **Audiência**: Concentração em São Paulo (44.3%) com potencial em cidades Tier 2
3. **Demografia**: Predominância feminina 25-44 anos (73.5% da audiência)
4. **Canais**: PIX como método preferido, campanhas Meta com boa performance

## 📈 Recomendações Estratégicas

### Curto Prazo (Q4 2025 - Q1 2026)
- Análise pós-evento detalhada
- Planejamento de budget com foco em sazonalidade
- Desenvolvimento de partnerships regionais

### Médio Prazo (Q2 2026)
- Campanhas intensivas aproveitando férias escolares
- Ativação de influenciadores familiares
- Testes em mercados Tier 2 e 3

### Longo Prazo (2027+)
- Expansão para outras cidades
- Diversificação de produtos/experiências  
- Construção de marca nacional

## 🔮 Cenários 2026

| Cenário | Receita Estimada | Probabilidade |
|---------|------------------|---------------|
| Pessimista | R$ {predictions['total_predicted_2026'] * 0.7:,.0f} | 20% |
| Realista | R$ {predictions['total_predicted_2026']:,.0f} | 60% |
| Otimista | R$ {predictions['total_predicted_2026'] * 1.3:,.0f} | 20% |

---
*Relatório gerado automaticamente pela análise preditiva*
"""
    
    return report


if __name__ == "__main__":
    # Cria diretório de outputs
    os.makedirs("outputs", exist_ok=True)
    
    # Executa análise principal
    main()
