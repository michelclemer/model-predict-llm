"""
Módulo para análise exploratória dos dados do Kidzhouse Festival.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple, Optional
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


class ExploratoryAnalysis:
    """Classe para análise exploratória de dados."""
    
    def __init__(self, sales_data: pd.DataFrame, ads_data: pd.DataFrame, 
                 audience_data: Dict[str, pd.DataFrame]):
        """
        Inicializa a análise exploratória.
        
        Args:
            sales_data: DataFrame com dados de vendas
            ads_data: DataFrame com dados de anúncios
            audience_data: Dicionário com dados de audiência
        """
        self.sales_data = sales_data
        self.ads_data = ads_data
        self.audience_data = audience_data
        
        # Configuração de estilo
        plt.style.use('default')
        sns.set_palette("husl")
        
    def analyze_sales_patterns(self) -> Dict:
        """Analisa padrões de vendas."""
        analysis = {}
        
        # Vendas por dia da semana
        sales_by_day = self.sales_data.groupby('day').agg({
            'quantity': 'sum',
            'final_value': 'sum'
        }).round(2)
        analysis['sales_by_day'] = sales_by_day
        
        # Vendas por categoria de ingresso
        sales_by_category = self.sales_data.groupby('ticket_category').agg({
            'quantity': 'sum',
            'final_value': 'sum'
        }).round(2)
        analysis['sales_by_category'] = sales_by_category
        
        # Vendas por método de pagamento
        sales_by_payment = self.sales_data.groupby('payment_method').agg({
            'quantity': 'sum',
            'final_value': 'sum'
        }).round(2)
        analysis['sales_by_payment'] = sales_by_payment
        
        # Análise de idades
        age_stats = self.sales_data['age'].describe()
        analysis['age_statistics'] = age_stats
        
        # Faixas etárias
        age_bins = [0, 25, 35, 45, 55, 100]
        age_labels = ['18-25', '26-35', '36-45', '46-55', '55+']
        self.sales_data['age_group'] = pd.cut(self.sales_data['age'], 
                                            bins=age_bins, labels=age_labels)
        
        sales_by_age = self.sales_data.groupby('age_group').agg({
            'quantity': 'sum',
            'final_value': 'sum'
        }).round(2)
        analysis['sales_by_age_group'] = sales_by_age
        
        return analysis
    
    def analyze_ads_performance(self) -> Dict:
        """Analisa performance das campanhas."""
        analysis = {}
        
        # Filtra campanhas com investimento
        active_ads = self.ads_data[self.ads_data['spend_brl'] > 0].copy()
        
        if len(active_ads) == 0:
            return {'error': 'Nenhuma campanha ativa encontrada'}
        
        # Performance por tipo de campanha
        performance_by_type = active_ads.groupby('campaign_type').agg({
            'spend_brl': 'sum',
            'reach': 'sum',
            'impressions': 'sum',
            'link_clicks': 'sum'
        }).round(2)
        
        # Calcula métricas
        performance_by_type['cpm'] = (performance_by_type['spend_brl'] / 
                                     performance_by_type['impressions'] * 1000)
        performance_by_type['cpc'] = (performance_by_type['spend_brl'] / 
                                     performance_by_type['link_clicks'])
        performance_by_type['ctr'] = (performance_by_type['link_clicks'] / 
                                     performance_by_type['impressions'] * 100)
        
        analysis['performance_by_campaign_type'] = performance_by_type
        
        # Top campanhas por ROAS
        top_campaigns = active_ads.nlargest(10, 'spend_brl')[
            ['campaign_name', 'spend_brl', 'reach', 'link_clicks', 'cpc_brl']
        ]
        analysis['top_campaigns'] = top_campaigns
        
        # Análise temporal
        daily_performance = active_ads.groupby('start_date').agg({
            'spend_brl': 'sum',
            'reach': 'sum',
            'impressions': 'sum'
        }).round(2)
        analysis['daily_performance'] = daily_performance
        
        return analysis
    
    def analyze_audience_insights(self) -> Dict:
        """Analisa insights de audiência."""
        analysis = {}
        
        if 'cities' in self.audience_data:
            cities_df = self.audience_data['cities']
            analysis['top_cities'] = cities_df.head(10)
            
        if 'demographics' in self.audience_data:
            demo_df = self.audience_data['demographics']
            demo_df['total_pct'] = demo_df['women_pct'] + demo_df['men_pct']
            analysis['demographics'] = demo_df
            
        if 'countries' in self.audience_data:
            countries_df = self.audience_data['countries']
            analysis['countries'] = countries_df
            
        return analysis
    
    def find_correlations(self) -> Dict:
        """Encontra correlações entre datasets."""
        correlations = {}
        
        # Correlação básica em vendas
        numeric_sales = self.sales_data.select_dtypes(include=[np.number])
        sales_corr = numeric_sales.corr()
        correlations['sales_correlation'] = sales_corr
        
        # Correlação em anúncios
        active_ads = self.ads_data[self.ads_data['spend_brl'] > 0]
        if len(active_ads) > 0:
            numeric_ads = active_ads.select_dtypes(include=[np.number])
            ads_corr = numeric_ads.corr()
            correlations['ads_correlation'] = ads_corr
        
        return correlations
    
    def create_summary_report(self) -> str:
        """Cria um relatório resumido da análise."""
        sales_analysis = self.analyze_sales_patterns()
        ads_analysis = self.analyze_ads_performance()
        audience_analysis = self.analyze_audience_insights()
        
        report = []
        report.append("=" * 60)
        report.append("RELATÓRIO DE ANÁLISE EXPLORATÓRIA - KIDZHOUSE FESTIVAL 2025")
        report.append("=" * 60)
        
        # Resumo de vendas
        report.append("\\n📊 ANÁLISE DE VENDAS:")
        report.append("-" * 30)
        
        total_tickets = self.sales_data['quantity'].sum()
        total_revenue = self.sales_data['final_value'].sum()
        avg_ticket = self.sales_data['final_value'].mean()
        
        report.append(f"• Total de ingressos vendidos: {total_tickets:,.0f}")
        report.append(f"• Receita total: R$ {total_revenue:,.2f}")
        report.append(f"• Ticket médio: R$ {avg_ticket:.2f}")
        
        # Top categorias
        if 'sales_by_category' in sales_analysis:
            top_category = sales_analysis['sales_by_category']['final_value'].idxmax()
            report.append(f"• Categoria mais vendida: {top_category}")
        
        # Análise de anúncios
        if 'performance_by_campaign_type' in ads_analysis:
            report.append("\\n📱 ANÁLISE DE CAMPANHAS:")
            report.append("-" * 30)
            
            perf = ads_analysis['performance_by_campaign_type']
            total_spend = perf['spend_brl'].sum()
            total_reach = perf['reach'].sum()
            
            report.append(f"• Investimento total: R$ {total_spend:,.2f}")
            report.append(f"• Alcance total: {total_reach:,.0f} pessoas")
            
            if len(perf) > 0:
                best_type = perf['ctr'].idxmax()
                report.append(f"• Melhor CTR: {best_type}")
        
        # Análise de audiência
        if 'top_cities' in audience_analysis:
            report.append("\\n🏙️ ANÁLISE DE AUDIÊNCIA:")
            report.append("-" * 30)
            
            top_city = audience_analysis['top_cities'].iloc[0]['city']
            top_pct = audience_analysis['top_cities'].iloc[0]['percentage']
            report.append(f"• Cidade principal: {top_city} ({top_pct}%)")
        
        if 'demographics' in audience_analysis:
            demo = audience_analysis['demographics']
            main_age = demo.loc[demo['total_pct'].idxmax(), 'age_range']
            report.append(f"• Faixa etária predominante: {main_age}")
        
        report.append("\\n" + "=" * 60)
        
        return "\\n".join(report)
    
    def plot_sales_overview(self) -> go.Figure:
        """Cria gráfico overview das vendas."""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=['Vendas por Dia', 'Vendas por Categoria', 
                          'Vendas por Pagamento', 'Distribuição de Idades'],
            specs=[[{"type": "bar"}, {"type": "pie"}],
                   [{"type": "bar"}, {"type": "histogram"}]]
        )
        
        # Vendas por dia
        sales_by_day = self.sales_data.groupby('day')['final_value'].sum().reset_index()
        fig.add_trace(
            go.Bar(x=sales_by_day['day'], y=sales_by_day['final_value'], 
                   name='Receita por Dia'),
            row=1, col=1
        )
        
        # Vendas por categoria
        sales_by_cat = self.sales_data.groupby('ticket_category')['final_value'].sum()
        fig.add_trace(
            go.Pie(labels=sales_by_cat.index, values=sales_by_cat.values,
                   name='Receita por Categoria'),
            row=1, col=2
        )
        
        # Vendas por método de pagamento
        sales_by_payment = self.sales_data.groupby('payment_method')['final_value'].sum().reset_index()
        fig.add_trace(
            go.Bar(x=sales_by_payment['payment_method'], y=sales_by_payment['final_value'],
                   name='Receita por Pagamento'),
            row=2, col=1
        )
        
        # Distribuição de idades
        fig.add_trace(
            go.Histogram(x=self.sales_data['age'], name='Distribuição de Idades',
                        nbinsx=20),
            row=2, col=2
        )
        
        fig.update_layout(
            title_text="Overview das Vendas - Kidzhouse Festival 2025",
            showlegend=False,
            height=800
        )
        
        return fig