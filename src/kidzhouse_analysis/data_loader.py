"""
Módulo para carregamento e limpeza de dados do Kidzhouse Festival.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, Tuple, Optional
import re
from datetime import datetime, timedelta


class DataLoader:
    """Classe responsável pelo carregamento e limpeza dos dados."""
    
    def __init__(self, data_dir: str = "data"):
        """
        Inicializa o carregador de dados.
        
        Args:
            data_dir: Diretório onde estão os arquivos CSV
        """
        self.data_dir = Path(data_dir)
        self.sales_data = None
        self.ads_data = None
        self.audience_data = None
        
    def load_all_data(self) -> Dict[str, pd.DataFrame]:
        """
        Carrega todos os datasets.
        
        Returns:
            Dicionário com os datasets carregados
        """
        datasets = {}
        
        # Carrega dados de vendas (mailing)
        datasets['sales'] = self.load_sales_data()
        
        # Carrega dados de anúncios
        datasets['ads'] = self.load_ads_data()
        
        # Carrega dados de audiência social
        datasets['audience'] = self.load_audience_data()
        
        return datasets
    
    def load_sales_data(self) -> pd.DataFrame:
        """Carrega e limpa os dados de vendas."""
        file_path = self.data_dir / "Mailing - KidzHouse Festival 2025 - Mailing.csv"
        
        # Abordagem robusta: lê linha por linha e reconstrói CSV válido
        valid_rows = []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Pega o cabeçalho da linha 2 (linha 1 tem problema)
        header = lines[1].strip()
        
        # Processa cada linha de dados
        for line in lines[2:]:  # Pula as 2 primeiras linhas
            line = line.strip()
            if line:  # Só linhas não vazias
                # Conta vírgulas para detectar colunas
                # Se tem uma vírgula extra no campo de ingresso, vamos tratar
                parts = line.split(',')
                
                if len(parts) >= 7:  # Tem pelo menos as colunas básicas
                    # Se tem 8 partes, é provável que a segunda tenha vírgula extra
                    if len(parts) == 8:
                        # Junta a segunda e terceira parte (campo ingresso)
                        new_parts = [
                            parts[0],  # payment_method
                            parts[1] + parts[2],  # ticket_type (com vírgula)
                            parts[3],  # quantity
                            parts[4],  # coupon_name
                            parts[5],  # discount_value
                            parts[6],  # final_value
                            parts[7]   # birth_date
                        ]
                        parts = new_parts
                    
                    # Garante que temos exatamente 7 colunas
                    if len(parts) >= 7:
                        valid_rows.append(parts[:7])
        
        # Cria DataFrame a partir das linhas válidas
        columns = [
            'payment_method', 'ticket_type', 'quantity', 
            'coupon_name', 'discount_value', 'final_value', 'birth_date'
        ]
        
        df = pd.DataFrame(valid_rows, columns=columns)
        
        # Remove linhas com dados faltantes essenciais
        df = df.dropna(subset=['payment_method', 'ticket_type'])
        df = df[df['payment_method'].str.len() > 0]
        
        # Limpa valores monetários
        df['final_value'] = df['final_value'].astype(str).str.replace('$', '').str.replace(' ', '')
        df['final_value'] = df['final_value'].str.replace('-', '0').str.replace('"', '')
        df['final_value'] = pd.to_numeric(df['final_value'], errors='coerce').fillna(0)
        
        # Converte datas
        df['birth_date'] = pd.to_datetime(df['birth_date'], errors='coerce')
        
        # Calcula idade
        current_year = 2025
        df['age'] = current_year - df['birth_date'].dt.year
        df['age'] = df['age'].fillna(30)  # Idade padrão para valores faltantes
        
        # Extrai informações do ticket
        df['day'] = df['ticket_type'].str.extract(r'(SEXTA|SÁBADO|DOMINGO)', expand=False)
        df['session'] = df['ticket_type'].str.extract(r'(MANHÃ|TARDE)', expand=False)
        df['ticket_category'] = df['ticket_type'].str.extract(r'(SOLIDÁRIO|COMBO|MEIA|CORTESIA)', expand=False)
        
        # Limpa dados problemáticos
        df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(1)
        
        # Preenche valores faltantes com padrões sensatos
        df['day'] = df['day'].fillna('SÁBADO')
        df['ticket_category'] = df['ticket_category'].fillna('SOLIDÁRIO')
        df['session'] = df['session'].fillna('TARDE')
        
        # Remove linhas ainda problemáticas
        df = df[df['payment_method'].isin(['pix', 'creditCard', 'free', 'none'])]
        
        print(f"✅ Dados de vendas carregados: {len(df)} registros válidos")
        
        self.sales_data = df
        return df
    
    def load_ads_data(self) -> pd.DataFrame:
        """Carrega e limpa os dados de anúncios do Meta."""
        file_path = self.data_dir / "Meta Ads - KidzHouse Festival 2025 - Meta Ads.csv"
        
        df = pd.read_csv(file_path)
        
        # Converte datas
        df['start_date'] = pd.to_datetime(df['Início dos relatórios'])
        df['end_date'] = pd.to_datetime(df['Término dos relatórios'])
        
        # Renomeia colunas importantes
        column_mapping = {
            'Nome da campanha': 'campaign_name',
            'Veiculação da campanha': 'campaign_status',
            'Alcance': 'reach',
            'Impressões': 'impressions',
            'Visualizações': 'video_views',
            'Engajamento com a Página': 'page_engagement',
            'Cliques no link': 'link_clicks',
            'Valor usado (BRL)': 'spend_brl',
            'CPC (custo por clique no link) (BRL)': 'cpc_brl',
            'CTR (todos)': 'ctr',
            'Frequência': 'frequency'
        }
        
        for old_col, new_col in column_mapping.items():
            if old_col in df.columns:
                df[new_col] = df[old_col]
        
        # Converte colunas numéricas
        numeric_cols = ['reach', 'impressions', 'video_views', 'page_engagement', 
                       'link_clicks', 'spend_brl', 'cpc_brl', 'ctr', 'frequency']
        
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
        # Remove campanhas inativas sem dados
        df = df[(df['campaign_status'] != 'inactive') | (df['spend_brl'] > 0)]
        
        # Extrai tipo de campanha
        df['campaign_type'] = df['campaign_name'].str.extract(r'(CONVERSAO|THRUPLAY|ALCANCE)')
        
        self.ads_data = df
        return df
    
    def load_audience_data(self) -> pd.DataFrame:
        """Carrega e processa os dados de audiência social."""
        file_path = self.data_dir / "Social Audience - KidzHouse Festival 2025 - Público.csv"
        
        # Lê o arquivo linha por linha para processar estrutura complexa
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f.readlines()]
        
        audience_data = []
        
        # Processa seção de cidades (linhas 2-3)
        cities_line = lines[2].split(',')
        cities_values = [float(v) for v in lines[3].split(',') if v.strip()]
        cities = [c.strip('"') for c in cities_line if c.strip('"')]
        
        # Garante que temos o mesmo número de cidades e valores
        min_len = min(len(cities), len(cities_values))
        for i in range(min_len):
            audience_data.append({
                'segment_type': 'city',
                'segment_name': cities[i],
                'percentage': cities_values[i],
                'gender': None,
                'age_group': None
            })
        
        # Processa seção de faixa etária e gênero (linhas 7-12)
        for i in range(7, 13):  # Linhas de 18-24 até 65+
            if i < len(lines):
                parts = lines[i].split(',')
                if len(parts) >= 3 and parts[0].strip():
                    age_group = parts[0].strip()
                    try:
                        # Mulheres
                        if parts[1].strip():
                            women_pct = float(parts[1])
                            audience_data.append({
                                'segment_type': 'demographics',
                                'segment_name': f"{age_group}_F",
                                'percentage': women_pct,
                                'gender': 'F',
                                'age_group': age_group
                            })
                        
                        # Homens  
                        if parts[2].strip():
                            men_pct = float(parts[2])
                            audience_data.append({
                                'segment_type': 'demographics',
                                'segment_name': f"{age_group}_M",
                                'percentage': men_pct,
                                'gender': 'M',
                                'age_group': age_group
                            })
                    except (ValueError, IndexError):
                        continue
        
        # Processa seção de países (linhas 15-16)
        if len(lines) > 16:
            countries_line = lines[15].split(',')
            countries_values = [float(v) for v in lines[16].split(',') if v.strip()]
            countries = [c.strip() for c in countries_line if c.strip()]
            
            min_len = min(len(countries), len(countries_values))
            for i in range(min_len):
                audience_data.append({
                    'segment_type': 'country',
                    'segment_name': countries[i],
                    'percentage': countries_values[i],
                    'gender': None,
                    'age_group': None
                })
        
        # Cria DataFrame
        df = pd.DataFrame(audience_data)
        
        # Adiciona metadados úteis
        df['data_source'] = 'social_media'
        df['collection_date'] = '2025-01-01'  # Data estimada
        
        print(f"✅ Dados de audiência carregados: {len(df)} segmentos")
        
        self.audience_data = df
        return df
    
    def get_summary_stats(self) -> Dict:
        """Retorna estatísticas resumidas dos dados."""
        if not all([self.sales_data is not None, self.ads_data is not None]):
            raise ValueError("Dados não carregados. Execute load_all_data() primeiro.")
        
        stats = {
            'sales': {
                'total_tickets': self.sales_data['quantity'].sum(),
                'total_revenue': self.sales_data['final_value'].sum(),
                'unique_customers': len(self.sales_data),
                'avg_ticket_price': self.sales_data['final_value'].mean(),
                'payment_methods': self.sales_data['payment_method'].value_counts().to_dict()
            },
            'ads': {
                'total_spend': self.ads_data['spend_brl'].sum(),
                'total_reach': self.ads_data['reach'].sum(),
                'total_impressions': self.ads_data['impressions'].sum(),
                'avg_cpc': self.ads_data['cpc_brl'].mean(),
                'campaigns_count': len(self.ads_data[self.ads_data['spend_brl'] > 0])
            }
        }
        
        return stats