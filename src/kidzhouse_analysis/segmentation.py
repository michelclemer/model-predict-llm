"""
Módulo para segmentação de clientes e audiência do Kidzhouse Festival.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import seaborn as sns


class CustomerSegmentation:
    """Classe para segmentação de clientes e estratégias."""
    
    def __init__(self, sales_data: pd.DataFrame, audience_data: Dict[str, pd.DataFrame]):
        """
        Inicializa a segmentação.
        
        Args:
            sales_data: DataFrame com dados de vendas
            audience_data: Dicionário com dados de audiência
        """
        self.sales_data = sales_data
        self.audience_data = audience_data
        self.segments = None
        
    def create_customer_segments(self, n_clusters: int = 5) -> Dict:
        """Cria segmentos de clientes baseado em comportamento de compra."""
        # Prepara dados para clustering
        customer_features = self.sales_data.groupby('payment_method').agg({
            'final_value': ['sum', 'mean', 'count'],
            'quantity': ['sum', 'mean'],
            'age': 'mean'
        }).reset_index()
        
        # Flatten column names
        customer_features.columns = [
            'payment_method', 'total_spent', 'avg_ticket', 'frequency',
            'total_quantity', 'avg_quantity', 'avg_age'
        ]
        
        # Features para clustering
        feature_cols = ['total_spent', 'avg_ticket', 'frequency', 'avg_age']
        X = customer_features[feature_cols].fillna(0)
        
        # Normalização
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # K-means clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        customer_features['segment'] = kmeans.fit_predict(X_scaled)
        
        # Análise dos segmentos
        segment_analysis = customer_features.groupby('segment').agg({
            'total_spent': 'mean',
            'avg_ticket': 'mean',
            'frequency': 'mean',
            'avg_age': 'mean'
        }).round(2)
        
        # Nomeia segmentos baseado em características
        segment_names = self._name_segments(segment_analysis)
        customer_features['segment_name'] = customer_features['segment'].map(segment_names)
        
        self.segments = customer_features
        
        return {
            'customer_segments': customer_features,
            'segment_analysis': segment_analysis,
            'segment_names': segment_names,
            'clustering_model': kmeans,
            'scaler': scaler
        }
    
    def _name_segments(self, segment_analysis: pd.DataFrame) -> Dict[int, str]:
        """Nomeia segmentos baseado em características."""
        names = {}
        
        for idx, row in segment_analysis.iterrows():
            if row['total_spent'] > segment_analysis['total_spent'].quantile(0.8):
                if row['frequency'] > segment_analysis['frequency'].median():
                    names[idx] = "VIP Frequentes"
                else:
                    names[idx] = "Alto Valor"
            elif row['frequency'] > segment_analysis['frequency'].quantile(0.7):
                names[idx] = "Frequentes Econômicos"
            elif row['avg_age'] < 30:
                names[idx] = "Jovens Exploradores"
            else:
                names[idx] = "Ocasionais"
        
        return names
    
    def geographic_segmentation(self) -> Dict:
        """Cria segmentação geográfica baseada na audiência."""
        if 'cities' not in self.audience_data:
            return {'error': 'Dados de cidades não disponíveis'}
        
        cities_df = self.audience_data['cities'].copy()
        
        # Categoriza cidades por penetração
        cities_df['tier'] = pd.cut(
            cities_df['percentage'],
            bins=[0, 1, 3, 10, 100],
            labels=['Tier 4', 'Tier 3', 'Tier 2', 'Tier 1']
        )
        
        # Estratégias por tier
        strategies = {
            'Tier 1': {
                'description': 'Mercados principais (>10% da audiência)',
                'strategy': 'Campanhas intensivas, eventos premium, parcerias locais',
                'budget_allocation': '50%',
                'channels': ['Meta Ads', 'Google Ads', 'Influenciadores', 'TV Local']
            },
            'Tier 2': {
                'description': 'Mercados secundários (3-10% da audiência)',
                'strategy': 'Campanhas segmentadas, promoções especiais',
                'budget_allocation': '30%',
                'channels': ['Meta Ads', 'Google Ads', 'Rádio Local']
            },
            'Tier 3': {
                'description': 'Mercados emergentes (1-3% da audiência)',
                'strategy': 'Testes de mercado, campanhas experimentais',
                'budget_allocation': '15%',
                'channels': ['Meta Ads', 'Mídia Social Orgânica']
            },
            'Tier 4': {
                'description': 'Mercados exploratórios (<1% da audiência)',
                'strategy': 'Presença digital básica, teste de interesse',
                'budget_allocation': '5%',
                'channels': ['Meta Ads (teste)', 'Conteúdo Orgânico']
            }
        }
        
        return {
            'cities_segmentation': cities_df,
            'tier_strategies': strategies,
            'tier_summary': cities_df.groupby('tier').agg({
                'percentage': 'sum',
                'city': 'count'
            }).rename(columns={'city': 'num_cities'})
        }
    
    def demographic_segmentation(self) -> Dict:
        """Cria segmentação demográfica."""
        if 'demographics' not in self.audience_data:
            return {'error': 'Dados demográficos não disponíveis'}
        
        demo_df = self.audience_data['demographics'].copy()
        
        # Calcula valores absolutos (assumindo 100% = 100k pessoas)
        total_audience = 100000  # Estimativa
        demo_df['women_abs'] = demo_df['women_pct'] * total_audience / 100
        demo_df['men_abs'] = demo_df['men_pct'] * total_audience / 100
        demo_df['total_abs'] = demo_df['women_abs'] + demo_df['men_abs']
        
        # Estratégias por faixa etária
        age_strategies = {
            '18-24': {
                'strategy': 'Conteúdo viral, influenciadores Gen Z, preços estudante',
                'channels': ['TikTok', 'Instagram', 'Snapchat'],
                'budget_pct': demo_df[demo_df['age_range'] == '18-24']['total_pct'].iloc[0] if len(demo_df[demo_df['age_range'] == '18-24']) > 0 else 0
            },
            '25-34': {
                'strategy': 'Foco em famílias jovens, conveniência, experiências',
                'channels': ['Instagram', 'Facebook', 'Google Ads'],
                'budget_pct': demo_df[demo_df['age_range'] == '25-34']['total_pct'].iloc[0] if len(demo_df[demo_df['age_range'] == '25-34']) > 0 else 0
            },
            '35-44': {
                'strategy': 'Atividades familiares, educação, valor agregado',
                'channels': ['Facebook', 'Google Ads', 'Email Marketing'],
                'budget_pct': demo_df[demo_df['age_range'] == '35-44']['total_pct'].iloc[0] if len(demo_df[demo_df['age_range'] == '35-44']) > 0 else 0
            },
            '45-54': {
                'strategy': 'Nostalgia, tradição familiar, comodidade',
                'channels': ['Facebook', 'Email', 'WhatsApp'],
                'budget_pct': demo_df[demo_df['age_range'] == '45-54']['total_pct'].iloc[0] if len(demo_df[demo_df['age_range'] == '45-54']) > 0 else 0
            },
            '55+': {
                'strategy': 'Atividades com netos, acessibilidade',
                'channels': ['Facebook', 'WhatsApp', 'Rádio'],
                'budget_pct': demo_df[demo_df['age_range'].str.contains('5', na=False)]['total_pct'].sum()
            }
        }
        
        return {
            'demographics_data': demo_df,
            'age_strategies': age_strategies,
            'gender_distribution': {
                'total_women_pct': demo_df['women_pct'].sum(),
                'total_men_pct': demo_df['men_pct'].sum()
            }
        }
    
    def create_activation_strategies(self) -> Dict:
        """Cria estratégias de ativação para 2026."""
        geo_seg = self.geographic_segmentation()
        demo_seg = self.demographic_segmentation()
        
        # Estratégias integradas
        activation_strategies = {
            '1. Estratégia de Expansão Geográfica': {
                'description': 'Expandir presença nas cidades Tier 2 e 3',
                'tactics': [
                    'Parcerias com venues locais nas cidades Tier 2',
                    'Campanhas de awareness em Guarulhos, Osasco e Santos',
                    'Teste de pop-ups em cidades Tier 3',
                    'Programa de embaixadores locais'
                ],
                'budget': '35% do orçamento total',
                'kpis': ['Penetração por cidade', 'Cost per acquisition', 'LTV por região']
            },
            
            '2. Estratégia Demográfica "Família 360"': {
                'description': 'Ativar diferentes faixas etárias simultaneamente',
                'tactics': [
                    'Combos familiares multi-geracionais',
                    'Atividades específicas por idade (18-24: games; 35-44: workshops)',
                    'Horários diferenciados (manhã para famílias, tarde para jovens)',
                    'Programa de fidelidade familiar'
                ],
                'budget': '40% do orçamento total',
                'kpis': ['Ticket médio familiar', 'Satisfação por faixa etária', 'Repeat attendance']
            },
            
            '3. Estratégia Digital-First': {
                'description': 'Aproveitar o momentum digital pós-2025',
                'tactics': [
                    'App exclusivo do festival com gamificação',
                    'Realidade aumentada nas ativações',
                    'Lives e conteúdo exclusivo pré-evento',
                    'Marketplace digital de produtos do festival'
                ],
                'budget': '15% do orçamento total',
                'kpis': ['Engagement digital', 'Downloads do app', 'Conversão digital→presencial']
            },
            
            '4. Estratégia de Sazonalidade "Férias de Julho"': {
                'description': 'Capitalizar nas férias escolares de julho',
                'tactics': [
                    'Parceria com escolas para atividades educativas',
                    'Pacotes de férias com hotéis locais',
                    'Atividades outdoor (aproveitar inverno paulista)',
                    'Programação estendida (5 dias ao invés de 3)'
                ],
                'budget': '10% do orçamento total',
                'kpis': ['Ocupação hoteleira', 'Participação de crianças', 'Duration of stay']
            }
        }
        
        return {
            'activation_strategies': activation_strategies,
            'implementation_timeline': self._create_implementation_timeline(),
            'risk_mitigation': self._create_risk_mitigation_plan()
        }
    
    def _create_implementation_timeline(self) -> Dict:
        """Cria cronograma de implementação."""
        return {
            'Q4 2025 (Out-Dez)': [
                'Análise pós-evento 2025',
                'Definição de budget 2026',
                'Seleção de parceiros locais'
            ],
            'Q1 2026 (Jan-Mar)': [
                'Lançamento de campanhas awareness',
                'Desenvolvimento do app',
                'Negociação com venues'
            ],
            'Q2 2026 (Abr-Jun)': [
                'Campanhas de vendas intensivas',
                'Ativação de influenciadores',
                'Finalização de parcerias'
            ],
            'Q3 2026 (Jul)': [
                'Execução do evento',
                'Monitoramento em tempo real',
                'Ajustes durante o evento'
            ]
        }
    
    def _create_risk_mitigation_plan(self) -> Dict:
        """Cria plano de mitigação de riscos."""
        return {
            'Risco: Sazonalidade Julho': {
                'probability': 'Alta',
                'impact': 'Médio',
                'mitigation': 'Campanhas educativas sobre benefícios do inverno, atividades indoor'
            },
            'Risco: Competição local': {
                'probability': 'Média', 
                'impact': 'Alto',
                'mitigation': 'Diferenciação clara, parcerias exclusivas'
            },
            'Risco: Economia/Inflação': {
                'probability': 'Média',
                'impact': 'Alto', 
                'mitigation': 'Múltiplas faixas de preço, parcelamento, early bird'
            },
            'Risco: Clima adverso': {
                'probability': 'Baixa',
                'impact': 'Alto',
                'mitigation': 'Estruturas cobertas, seguro evento, plano B indoor'
            }
        }
    
    def generate_segmentation_report(self) -> str:
        """Gera relatório de segmentação."""
        customer_seg = self.create_customer_segments()
        geo_seg = self.geographic_segmentation()
        demo_seg = self.demographic_segmentation()
        activation = self.create_activation_strategies()
        
        report = []
        report.append("=" * 60)
        report.append("RELATÓRIO DE SEGMENTAÇÃO - KIDZHOUSE FESTIVAL 2026")
        report.append("=" * 60)
        
        # Segmentação de clientes
        if 'customer_segments' in customer_seg:
            report.append("\\n🎯 SEGMENTAÇÃO DE CLIENTES:")
            report.append("-" * 40)
            
            segments = customer_seg['customer_segments']
            for _, segment in segments.iterrows():
                report.append(f"• {segment['segment_name']}: R$ {segment['total_spent']:.0f} médio")
        
        # Segmentação geográfica
        if 'tier_summary' in geo_seg:
            report.append("\\n🗺️ SEGMENTAÇÃO GEOGRÁFICA:")
            report.append("-" * 40)
            
            for tier, data in geo_seg['tier_summary'].iterrows():
                report.append(f"• {tier}: {data['num_cities']} cidades, {data['percentage']:.1f}% audiência")
        
        # Top estratégias
        report.append("\\n🚀 ESTRATÉGIAS PRIORITÁRIAS 2026:")
        report.append("-" * 40)
        
        for i, (strategy_name, strategy_data) in enumerate(activation['activation_strategies'].items(), 1):
            if i <= 3:  # Top 3
                report.append(f"• {strategy_name}")
                report.append(f"  Budget: {strategy_data['budget']}")
        
        report.append("\\n" + "=" * 60)
        
        return "\\n".join(report)