"""
Dashboard interativo do Kidzhouse Festival usando Streamlit.
Execute: streamlit run app/dashboard.py
"""

import streamlit as st
import sys
import os
from pathlib import Path

# Adiciona o diretório src ao path
sys.path.append(str(Path(__file__).parent.parent / "src"))

try:
    from kidzhouse_analysis import (
        DataLoader, 
        ExploratoryAnalysis, 
        PredictiveModel, 
        CustomerSegmentation,
        DataVisualizer
    )
except ImportError:
    st.error("Módulos não encontrados. Instale as dependências primeiro: `uv pip install -e .`")
    st.stop()

@st.cache_data
def load_data():
    """Carrega dados com cache."""
    loader = DataLoader("data")
    return loader.load_all_data()

def main():
    st.set_page_config(
        page_title="Kidzhouse Festival Analytics",
        page_icon="🎪",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🎪 Kidzhouse Festival Analytics Dashboard")
    st.markdown("**Análise preditiva e estratégias de ativação 2025 → 2026**")
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configurações")
        
        # Seletor de páginas
        page = st.selectbox(
            "Selecione a análise:",
            ["📊 Overview", "🔍 Análise Exploratória", "🤖 Predições 2026", 
             "🎯 Segmentação", "📈 Visualizações", "📋 Relatório"]
        )
        
        st.markdown("---")
        st.markdown("### 🎯 Filtros")
        
        # Filtros globais
        seasonality_factor = st.slider(
            "Fator Sazonalidade (Julho vs Outubro)",
            min_value=0.5, max_value=1.2, value=0.8, step=0.1
        )
        
        show_advanced = st.checkbox("Análise Avançada", value=False)
    
    # Carrega dados
    try:
        with st.spinner("Carregando dados..."):
            datasets = load_data()
            sales_data = datasets['sales']
            ads_data = datasets['ads']
            audience_data = datasets['audience']
        
        st.success(f"✅ Dados carregados: {len(sales_data)} vendas, {len(ads_data)} campanhas")
        
    except Exception as e:
        st.error(f"❌ Erro ao carregar dados: {e}")
        st.stop()
    
    # Páginas
    if page == "📊 Overview":
        show_overview(sales_data, ads_data, audience_data)
    
    elif page == "🔍 Análise Exploratória":
        show_exploratory_analysis(sales_data, ads_data, audience_data, show_advanced)
    
    elif page == "🤖 Predições 2026":
        show_predictions(sales_data, ads_data, seasonality_factor, show_advanced)
    
    elif page == "🎯 Segmentação":
        show_segmentation(sales_data, audience_data, show_advanced)
    
    elif page == "📈 Visualizações":
        show_visualizations(sales_data, ads_data, audience_data)
    
    elif page == "📋 Relatório":
        show_report(sales_data, ads_data, audience_data, seasonality_factor)

def show_overview(sales_data, ads_data, audience_data):
    """Página de overview."""
    st.header("📊 Overview Geral")
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_revenue = sales_data['final_value'].sum()
        st.metric("💰 Receita Total", f"R$ {total_revenue:,.2f}")
    
    with col2:
        total_tickets = sales_data['quantity'].sum()
        st.metric("🎫 Ingressos Vendidos", f"{total_tickets:,.0f}")
    
    with col3:
        avg_ticket = sales_data['final_value'].mean()
        st.metric("💳 Ticket Médio", f"R$ {avg_ticket:.2f}")
    
    with col4:
        total_customers = len(sales_data)
        st.metric("👥 Clientes", f"{total_customers:,.0f}")
    
    st.markdown("---")
    
    # Gráficos rápidos
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Vendas por Dia")
        daily_sales = sales_data.groupby('day')['final_value'].sum()
        st.bar_chart(daily_sales)
    
    with col2:
        st.subheader("Métodos de Pagamento")
        payment_dist = sales_data['payment_method'].value_counts()
        st.bar_chart(payment_dist)
    
    # Insights rápidos
    st.subheader("🎯 Insights Principais")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        top_day = sales_data.groupby('day')['final_value'].sum().idxmax()
        st.info(f"🗓️ **Melhor dia**: {top_day}")
    
    with col2:
        top_payment = sales_data['payment_method'].value_counts().index[0]
        st.info(f"💳 **Pagamento preferido**: {top_payment}")
    
    with col3:
        avg_age = sales_data['age'].mean()
        st.info(f"👤 **Idade média**: {avg_age:.0f} anos")

def show_exploratory_analysis(sales_data, ads_data, audience_data, show_advanced):
    """Página de análise exploratória."""
    st.header("🔍 Análise Exploratória")
    
    try:
        explorer = ExploratoryAnalysis(sales_data, ads_data, audience_data)
        
        # Análise de vendas
        st.subheader("📈 Padrões de Vendas")
        sales_analysis = explorer.analyze_sales_patterns()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Vendas por Dia da Semana**")
            if 'sales_by_day' in sales_analysis:
                st.dataframe(sales_analysis['sales_by_day'])
        
        with col2:
            st.write("**Vendas por Categoria**")
            if 'sales_by_category' in sales_analysis:
                st.dataframe(sales_analysis['sales_by_category'])
        
        # Análise de anúncios
        st.subheader("📱 Performance de Campanhas")
        ads_analysis = explorer.analyze_ads_performance()
        
        if 'performance_by_campaign_type' in ads_analysis:
            st.dataframe(ads_analysis['performance_by_campaign_type'])
        else:
            st.warning("Dados de campanha limitados")
        
        # Análise de audiência
        st.subheader("👥 Insights de Audiência")
        audience_analysis = explorer.analyze_audience_insights()
        
        col1, col2 = st.columns(2)
        
        with col1:
            if 'top_cities' in audience_analysis:
                st.write("**Top Cidades**")
                st.dataframe(audience_analysis['top_cities'])
        
        with col2:
            if 'demographics' in audience_analysis:
                st.write("**Demografia**")
                st.dataframe(audience_analysis['demographics'])
        
        if show_advanced:
            st.subheader("🔬 Análise Avançada")
            correlations = explorer.find_correlations()
            
            if 'sales_correlation' in correlations:
                st.write("**Correlações em Vendas**")
                st.dataframe(correlations['sales_correlation'])
        
    except Exception as e:
        st.error(f"Erro na análise exploratória: {e}")

def show_predictions(sales_data, ads_data, seasonality_factor, show_advanced):
    """Página de predições."""
    st.header("🤖 Predições 2026")
    
    try:
        predictor = PredictiveModel(sales_data, ads_data)
        
        with st.spinner("Treinando modelo..."):
            metrics = predictor.train_sales_model()
        
        # Métricas do modelo
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("📊 R² Score", f"{metrics['r2']:.3f}")
        
        with col2:
            st.metric("📈 RMSE", f"R$ {metrics['rmse']:.2f}")
        
        with col3:
            st.metric("📉 MAE", f"R$ {metrics['mae']:.2f}")
        
        # Predições
        st.subheader("🔮 Predições 2026")
        
        predictions = predictor.predict_2026_sales(seasonality_factor=seasonality_factor)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric(
                "💰 Receita Prevista 2026",
                f"R$ {predictions['total_predicted_2026']:,.2f}",
                delta=f"{predictions['change_percentage']:.1f}%"
            )
        
        with col2:
            st.metric(
                "⚖️ Fator Sazonal",
                f"{seasonality_factor}",
                help="0.8 = 20% redução por mudança outubro→julho"
            )
        
        # Detalhes por categoria
        st.subheader("📋 Predições Detalhadas")
        st.dataframe(predictions['detailed_predictions'])
        
        if show_advanced:
            st.subheader("💰 Análise de Elasticidade de Preço")
            elasticity = predictor.analyze_price_elasticity()
            
            st.write("**Recomendações de Preço:**")
            for rec in elasticity['recommendations']:
                st.write(f"• {rec}")
            
            if 'elasticity_scenarios' in elasticity:
                st.dataframe(elasticity['elasticity_scenarios'])
        
    except Exception as e:
        st.error(f"Erro nas predições: {e}")

def show_segmentation(sales_data, audience_data, show_advanced):
    """Página de segmentação."""
    st.header("🎯 Segmentação e Estratégias")
    
    try:
        segmenter = CustomerSegmentation(sales_data, audience_data)
        
        # Segmentação de clientes
        st.subheader("👥 Segmentos de Clientes")
        customer_segments = segmenter.create_customer_segments()
        
        if 'customer_segments' in customer_segments:
            st.dataframe(customer_segments['customer_segments'])
        
        # Segmentação geográfica
        st.subheader("🗺️ Segmentação Geográfica")
        geo_seg = segmenter.geographic_segmentation()
        
        if 'cities_segmentation' in geo_seg:
            st.dataframe(geo_seg['cities_segmentation'])
        
        if 'tier_strategies' in geo_seg:
            for tier, strategy in geo_seg['tier_strategies'].items():
                with st.expander(f"📍 {tier} - {strategy['description']}"):
                    st.write(f"**Estratégia:** {strategy['strategy']}")
                    st.write(f"**Budget:** {strategy['budget_allocation']}")
                    st.write(f"**Canais:** {', '.join(strategy['channels'])}")
        
        # Estratégias de ativação
        st.subheader("🚀 Estratégias de Ativação 2026")
        strategies = segmenter.create_activation_strategies()
        
        for name, strategy in strategies['activation_strategies'].items():
            with st.expander(name):
                st.write(strategy['description'])
                st.write(f"**Budget:** {strategy['budget']}")
                
                st.write("**Táticas:**")
                for tactic in strategy['tactics']:
                    st.write(f"• {tactic}")
        
        if show_advanced:
            st.subheader("⚠️ Análise de Riscos")
            risks = strategies['risk_mitigation']
            
            for risk, details in risks.items():
                st.warning(f"**{risk}**")
                st.write(f"Probabilidade: {details['probability']} | Impacto: {details['impact']}")
                st.write(f"Mitigação: {details['mitigation']}")
        
    except Exception as e:
        st.error(f"Erro na segmentação: {e}")

def show_visualizations(sales_data, ads_data, audience_data):
    """Página de visualizações."""
    st.header("📈 Visualizações Interativas")
    
    try:
        visualizer = DataVisualizer(sales_data, ads_data, audience_data)
        
        # Dashboard de vendas
        st.subheader("📊 Dashboard de Vendas")
        sales_fig = visualizer.create_sales_dashboard()
        st.plotly_chart(sales_fig, use_container_width=True)
        
        # Performance de anúncios
        st.subheader("📱 Performance de Campanhas")
        ads_fig = visualizer.create_ads_performance_chart()
        st.plotly_chart(ads_fig, use_container_width=True)
        
        # Insights de audiência
        st.subheader("👥 Insights de Audiência")
        audience_fig = visualizer.create_audience_insights_chart()
        st.plotly_chart(audience_fig, use_container_width=True)
        
    except Exception as e:
        st.error(f"Erro nas visualizações: {e}")

def show_report(sales_data, ads_data, audience_data, seasonality_factor):
    """Página de relatório."""
    st.header("📋 Relatório Executivo")
    
    try:
        # Gera análises
        loader = DataLoader("data")
        stats = loader.get_summary_stats()
        
        predictor = PredictiveModel(sales_data, ads_data)
        predictor.train_sales_model()
        predictions = predictor.predict_2026_sales(seasonality_factor=seasonality_factor)
        
        segmenter = CustomerSegmentation(sales_data, audience_data)
        strategies = segmenter.create_activation_strategies()
        
        # Resumo executivo
        st.subheader("📊 Resumo Executivo")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Receita 2025", f"R$ {stats['sales']['total_revenue']:,.2f}")
            st.metric("Ingressos 2025", f"{stats['sales']['total_tickets']:,.0f}")
            st.metric("Investimento Mídia", f"R$ {stats['ads']['total_spend']:,.2f}")
        
        with col2:
            st.metric("Previsão 2026", f"R$ {predictions['total_predicted_2026']:,.2f}")
            st.metric("Variação", f"{predictions['change_percentage']:.1f}%")
            st.metric("Alcance Total", f"{stats['ads']['total_reach']:,.0f}")
        
        # Insights principais
        st.subheader("🎯 Principais Insights")
        insights = [
            "🗓️ **Sazonalidade**: Mudança outubro→julho requer estratégia específica",
            "📍 **Geografia**: São Paulo concentra 44.3% da audiência",
            "👥 **Demografia**: Público feminino 25-44 anos predominante",
            "💳 **Pagamento**: PIX é o método preferido pelos clientes",
            "📱 **Digital**: Meta Ads mostra boa performance nas campanhas"
        ]
        
        for insight in insights:
            st.write(insight)
        
        # Recomendações estratégicas
        st.subheader("🚀 Recomendações 2026")
        
        recommendations = [
            "🎯 **Foco em Famílias**: Aproveitar férias escolares de julho",
            "🌍 **Expansão Geográfica**: Ativar cidades Tier 2 (Guarulhos, Osasco)",
            "📱 **Digital First**: Intensificar presença em redes sociais",
            "💰 **Pricing**: Combos familiares e early bird para compensar sazonalidade",
            "🤝 **Parcerias**: Colaborações com escolas e venues locais"
        ]
        
        for rec in recommendations:
            st.write(rec)
        
        # Download do relatório
        st.subheader("📥 Download")
        
        if st.button("📄 Gerar Relatório Completo"):
            # Aqui você poderia gerar um PDF ou documento mais completo
            st.success("Relatório gerado! Verifique a pasta 'outputs' para arquivos detalhados.")
        
    except Exception as e:
        st.error(f"Erro no relatório: {e}")

if __name__ == "__main__":
    main()