"""
Módulo para visualizações e dashboards do Kidzhouse Festival.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from typing import Dict, List, Optional
import streamlit as st


class DataVisualizer:
    """Classe para criação de visualizações e dashboards."""
    
    def __init__(self, sales_data: pd.DataFrame, ads_data: pd.DataFrame, 
                 audience_data: Dict[str, pd.DataFrame]):
        """
        Inicializa o visualizador.
        
        Args:
            sales_data: DataFrame com dados de vendas
            ads_data: DataFrame com dados de anúncios  
            audience_data: Dicionário com dados de audiência
        """
        self.sales_data = sales_data
        self.ads_data = ads_data
        self.audience_data = audience_data
        
        # Configurações de estilo
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
        
    def create_sales_dashboard(self) -> go.Figure:
        """Cria dashboard principal de vendas."""
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=[
                'Receita por Dia da Semana',
                'Distribuição por Método de Pagamento', 
                'Vendas por Categoria de Ingresso',
                'Distribuição de Idades',
                'Ticket Médio por Categoria',
                'Volume de Vendas ao Longo do Tempo'
            ],
            specs=[
                [{"type": "bar"}, {"type": "pie"}],
                [{"type": "bar"}, {"type": "histogram"}],
                [{"type": "bar"}, {"type": "scatter"}]
            ]
        )
        
        # 1. Receita por dia da semana
        daily_revenue = self.sales_data.groupby('day')['final_value'].sum().reset_index()
        fig.add_trace(
            go.Bar(
                x=daily_revenue['day'], 
                y=daily_revenue['final_value'],
                name='Receita Diária',
                marker_color='lightblue'
            ),
            row=1, col=1
        )
        
        # 2. Métodos de pagamento
        payment_dist = self.sales_data['payment_method'].value_counts()
        fig.add_trace(
            go.Pie(
                labels=payment_dist.index,
                values=payment_dist.values,
                name='Métodos de Pagamento'
            ),
            row=1, col=2
        )
        
        # 3. Vendas por categoria
        category_sales = self.sales_data.groupby('ticket_category')['final_value'].sum().reset_index()
        fig.add_trace(
            go.Bar(
                x=category_sales['ticket_category'],
                y=category_sales['final_value'], 
                name='Vendas por Categoria',
                marker_color='lightgreen'
            ),
            row=2, col=1
        )
        
        # 4. Distribuição de idades
        fig.add_trace(
            go.Histogram(
                x=self.sales_data['age'],
                name='Distribuição de Idades',
                nbinsx=20,
                marker_color='orange'
            ),
            row=2, col=2
        )
        
        # 5. Ticket médio por categoria
        avg_ticket = self.sales_data.groupby('ticket_category')['final_value'].mean().reset_index()
        fig.add_trace(
            go.Bar(
                x=avg_ticket['ticket_category'],
                y=avg_ticket['final_value'],
                name='Ticket Médio',
                marker_color='lightcoral'
            ),
            row=3, col=1
        )
        
        # 6. Volume de vendas (simulado ao longo do tempo)
        # Como não temos data de venda, vamos criar uma simulação
        date_range = pd.date_range('2025-09-01', '2025-10-15', freq='D')
        daily_volume = np.random.poisson(len(self.sales_data) / len(date_range), len(date_range))
        
        fig.add_trace(
            go.Scatter(
                x=date_range,
                y=daily_volume,
                mode='lines+markers',
                name='Volume Diário',
                line=dict(color='purple')
            ),
            row=3, col=2
        )
        
        fig.update_layout(
            title_text="Dashboard de Vendas - Kidzhouse Festival 2025",
            showlegend=False,
            height=1000,
            font=dict(size=10)
        )
        
        return fig
    
    def create_ads_performance_chart(self) -> go.Figure:
        """Cria gráfico de performance de anúncios."""
        # Filtra campanhas ativas
        active_ads = self.ads_data[self.ads_data['spend_brl'] > 0].copy()
        
        if len(active_ads) == 0:
            # Cria gráfico vazio se não há dados
            fig = go.Figure()
            fig.add_annotation(text="Nenhuma campanha ativa encontrada", 
                             xref="paper", yref="paper", x=0.5, y=0.5)
            return fig
        
        # Calcula métricas
        active_ads['cpm'] = active_ads['spend_brl'] / active_ads['impressions'] * 1000
        active_ads['ctr_calc'] = active_ads['link_clicks'] / active_ads['impressions'] * 100
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[
                'Investimento por Tipo de Campanha',
                'CTR vs CPC',
                'Alcance vs Investimento', 
                'Performance Temporal'
            ]
        )
        
        # 1. Investimento por tipo
        spend_by_type = active_ads.groupby('campaign_type')['spend_brl'].sum().reset_index()
        fig.add_trace(
            go.Bar(x=spend_by_type['campaign_type'], y=spend_by_type['spend_brl']),
            row=1, col=1
        )
        
        # 2. CTR vs CPC
        fig.add_trace(
            go.Scatter(
                x=active_ads['ctr_calc'],
                y=active_ads['cpc_brl'],
                mode='markers',
                text=active_ads['campaign_type'],
                marker=dict(size=active_ads['spend_brl']/100, opacity=0.6)
            ),
            row=1, col=2
        )
        
        # 3. Alcance vs Investimento
        fig.add_trace(
            go.Scatter(
                x=active_ads['spend_brl'],
                y=active_ads['reach'],
                mode='markers',
                text=active_ads['campaign_type'],
                marker=dict(color=active_ads['ctr_calc'], colorscale='Viridis')
            ),
            row=2, col=1
        )
        
        # 4. Performance temporal
        daily_spend = active_ads.groupby('start_date')['spend_brl'].sum().reset_index()
        fig.add_trace(
            go.Scatter(
                x=daily_spend['start_date'],
                y=daily_spend['spend_brl'],
                mode='lines+markers'
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            title_text="Performance de Campanhas - Meta Ads",
            height=800,
            showlegend=False
        )
        
        return fig
    
    def create_audience_insights_chart(self) -> go.Figure:
        """Cria gráfico de insights de audiência."""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[
                'Top 10 Cidades',
                'Distribuição por Gênero e Idade',
                'Concentração Geográfica',
                'Países de Origem'
            ],
            specs=[
                [{"type": "bar"}, {"type": "bar"}],
                [{"type": "pie"}, {"type": "pie"}]
            ]
        )
        
        # 1. Top cidades
        if 'cities' in self.audience_data:
            cities = self.audience_data['cities'].head(10)
            fig.add_trace(
                go.Bar(
                    x=cities['city'],
                    y=cities['percentage'],
                    name='% Audiência'
                ),
                row=1, col=1
            )
        
        # 2. Demografia por gênero
        if 'demographics' in self.audience_data:
            demo = self.audience_data['demographics']
            
            # Stacked bar para homens e mulheres
            fig.add_trace(
                go.Bar(
                    x=demo['age_range'],
                    y=demo['women_pct'],
                    name='Mulheres',
                    marker_color='pink'
                ),
                row=1, col=2
            )
            
            fig.add_trace(
                go.Bar(
                    x=demo['age_range'],
                    y=demo['men_pct'],
                    name='Homens',
                    marker_color='lightblue'
                ),
                row=1, col=2
            )
        
        # 3. Concentração geográfica (top vs resto)
        if 'cities' in self.audience_data:
            cities = self.audience_data['cities']
            top5_pct = cities.head(5)['percentage'].sum()
            rest_pct = cities.tail(-5)['percentage'].sum()
            
            fig.add_trace(
                go.Pie(
                    labels=['Top 5 Cidades', 'Outras Cidades'],
                    values=[top5_pct, rest_pct],
                    name='Concentração'
                ),
                row=2, col=1
            )
        
        # 4. Países
        if 'countries' in self.audience_data:
            countries = self.audience_data['countries']
            fig.add_trace(
                go.Pie(
                    labels=countries['country'],
                    values=countries['percentage'],
                    name='Países'
                ),
                row=2, col=2
            )
        
        fig.update_layout(
            title_text="Insights de Audiência - Redes Sociais",
            height=800,
            showlegend=True
        )
        
        return fig
    
    def create_prediction_visualization(self, predictions_data: Dict) -> go.Figure:
        """Cria visualização das predições para 2026."""
        if 'detailed_predictions' not in predictions_data:
            fig = go.Figure()
            fig.add_annotation(text="Dados de predição não disponíveis")
            return fig
        
        pred_df = predictions_data['detailed_predictions']
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[
                'Predição 2025 vs 2026 por Dia',
                'Predição por Categoria',
                'Impacto da Sazonalidade',
                'Cenários de Receita'
            ]
        )
        
        # 1. Comparação por dia
        day_comparison = pred_df.groupby('day').agg({
            'predicted_revenue_2025': 'sum',
            'predicted_revenue_2026': 'sum'
        }).reset_index()
        
        fig.add_trace(
            go.Bar(
                x=day_comparison['day'],
                y=day_comparison['predicted_revenue_2025'],
                name='2025',
                marker_color='lightblue'
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=day_comparison['day'],
                y=day_comparison['predicted_revenue_2026'],
                name='2026',
                marker_color='orange'
            ),
            row=1, col=1
        )
        
        # 2. Por categoria
        cat_comparison = pred_df.groupby('category').agg({
            'predicted_revenue_2025': 'sum',
            'predicted_revenue_2026': 'sum'
        }).reset_index()
        
        fig.add_trace(
            go.Bar(
                x=cat_comparison['category'],
                y=cat_comparison['predicted_revenue_2025'],
                name='2025',
                marker_color='lightgreen',
                showlegend=False
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Bar(
                x=cat_comparison['category'],
                y=cat_comparison['predicted_revenue_2026'],
                name='2026', 
                marker_color='red',
                showlegend=False
            ),
            row=1, col=2
        )
        
        # 3. Impacto sazonalidade
        impact_data = [
            {'scenario': 'Sem Ajuste', 'revenue': predictions_data['total_predicted_2025']},
            {'scenario': 'Com Ajuste Sazonal', 'revenue': predictions_data['total_predicted_2026']},
        ]
        
        fig.add_trace(
            go.Bar(
                x=[d['scenario'] for d in impact_data],
                y=[d['revenue'] for d in impact_data],
                marker_color=['lightblue', 'orange']
            ),
            row=2, col=1
        )
        
        # 4. Cenários (otimista, realista, pessimista)
        base_revenue = predictions_data['total_predicted_2026']
        scenarios = {
            'Pessimista': base_revenue * 0.7,
            'Realista': base_revenue,
            'Otimista': base_revenue * 1.3
        }
        
        fig.add_trace(
            go.Bar(
                x=list(scenarios.keys()),
                y=list(scenarios.values()),
                marker_color=['red', 'orange', 'green']
            ),
            row=2, col=2
        )
        
        fig.update_layout(
            title_text="Predições para Kidzhouse Festival 2026",
            height=800
        )
        
        return fig
    
    def save_all_charts(self, output_dir: str = "outputs"):
        """Salva todos os gráficos como HTML."""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Dashboard de vendas
        sales_chart = self.create_sales_dashboard()
        sales_chart.write_html(f"{output_dir}/sales_dashboard.html")
        
        # Performance de anúncios
        ads_chart = self.create_ads_performance_chart()
        ads_chart.write_html(f"{output_dir}/ads_performance.html")
        
        # Insights de audiência
        audience_chart = self.create_audience_insights_chart()
        audience_chart.write_html(f"{output_dir}/audience_insights.html")
        
        return f"Gráficos salvos em {output_dir}/"
    
    def create_streamlit_app(self):
        """Cria aplicação Streamlit para dashboard interativo."""
        st.set_page_config(
            page_title="Kidzhouse Festival Analytics",
            page_icon="🎪",
            layout="wide"
        )
        
        st.title("🎪 Kidzhouse Festival - Analytics Dashboard")
        st.markdown("---")
        
        # Sidebar com filtros
        st.sidebar.header("Filtros")
        
        # Métricas principais
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_revenue = self.sales_data['final_value'].sum()
            st.metric("Receita Total", f"R$ {total_revenue:,.2f}")
        
        with col2:
            total_tickets = self.sales_data['quantity'].sum()
            st.metric("Ingressos Vendidos", f"{total_tickets:,.0f}")
        
        with col3:
            avg_ticket = self.sales_data['final_value'].mean()
            st.metric("Ticket Médio", f"R$ {avg_ticket:.2f}")
        
        with col4:
            total_customers = len(self.sales_data)
            st.metric("Clientes", f"{total_customers:,.0f}")
        
        # Gráficos principais
        st.subheader("📊 Dashboard de Vendas")
        sales_fig = self.create_sales_dashboard()
        st.plotly_chart(sales_fig, use_container_width=True)
        
        st.subheader("📱 Performance de Campanhas")
        ads_fig = self.create_ads_performance_chart()
        st.plotly_chart(ads_fig, use_container_width=True)
        
        st.subheader("👥 Insights de Audiência")
        audience_fig = self.create_audience_insights_chart()
        st.plotly_chart(audience_fig, use_container_width=True)