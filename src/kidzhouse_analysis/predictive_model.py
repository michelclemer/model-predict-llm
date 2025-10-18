"""
Módulo para modelos preditivos do Kidzhouse Festival.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib
from datetime import datetime, timedelta


class PredictiveModel:
    """Classe para modelos preditivos de vendas e performance."""
    
    def __init__(self, sales_data: pd.DataFrame, ads_data: pd.DataFrame):
        """
        Inicializa o modelo preditivo.
        
        Args:
            sales_data: DataFrame com dados de vendas
            ads_data: DataFrame com dados de anúncios
        """
        self.sales_data = sales_data
        self.ads_data = ads_data
        self.sales_model = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        
    def prepare_sales_features(self) -> Tuple[pd.DataFrame, pd.Series]:
        """Prepara features para predição de vendas."""
        # Cria agregações por dia e categoria
        daily_sales = self.sales_data.groupby(['day', 'ticket_category']).agg({
            'quantity': 'sum',
            'final_value': 'sum',
            'age': 'mean'
        }).reset_index()
        
        # Features categóricas
        categorical_features = ['day', 'ticket_category']
        for feature in categorical_features:
            le = LabelEncoder()
            daily_sales[f'{feature}_encoded'] = le.fit_transform(daily_sales[feature])
            self.label_encoders[feature] = le
        
        # Features numéricas
        feature_columns = ['day_encoded', 'ticket_category_encoded', 'age']
        X = daily_sales[feature_columns]
        y = daily_sales['final_value']
        
        return X, y
    
    def train_sales_model(self) -> Dict:
        """Treina modelo de predição de vendas."""
        X, y = self.prepare_sales_features()
        
        # Divide em treino e teste
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, random_state=42
        )
        
        # Treina Random Forest
        self.sales_model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            max_depth=10
        )
        
        self.sales_model.fit(X_train, y_train)
        
        # Avalia modelo
        y_pred = self.sales_model.predict(X_test)
        
        metrics = {
            'mae': mean_absolute_error(y_test, y_pred),
            'mse': mean_squared_error(y_test, y_pred),
            'rmse': np.sqrt(mean_squared_error(y_test, y_pred)),
            'r2': r2_score(y_test, y_pred)
        }
        
        # Feature importance
        feature_names = ['day_encoded', 'ticket_category_encoded', 'age']
        importance = dict(zip(feature_names, self.sales_model.feature_importances_))
        metrics['feature_importance'] = importance
        
        return metrics
    
    def predict_2026_sales(self, seasonality_factor: float = 0.8) -> Dict:
        """
        Prediz vendas para 2026 considerando mudança de sazonalidade.
        
        Args:
            seasonality_factor: Fator de ajuste sazonal (julho vs outubro)
            
        Returns:
            Dicionário com predições
        """
        if self.sales_model is None:
            raise ValueError("Modelo não treinado. Execute train_sales_model() primeiro.")
        
        # Prepara cenários para 2026
        scenarios = []
        
        # Cenários por dia da semana e categoria
        days = ['SEXTA', 'SÁBADO', 'DOMINGO']
        categories = ['SOLIDÁRIO', 'COMBO', 'MEIA']
        
        for day in days:
            for category in categories:
                # Codifica features
                day_encoded = self.label_encoders['day'].transform([day])[0]
                cat_encoded = self.label_encoders['ticket_category'].transform([category])[0]
                
                # Usa idade média dos dados históricos
                avg_age = self.sales_data['age'].mean()
                
                scenario_features = np.array([[day_encoded, cat_encoded, avg_age]])
                
                # Predição base
                base_prediction = self.sales_model.predict(scenario_features)[0]
                
                # Ajuste sazonal (julho é historicamente menor que outubro)
                adjusted_prediction = base_prediction * seasonality_factor
                
                scenarios.append({
                    'day': day,
                    'category': category,
                    'predicted_revenue_2025': base_prediction,
                    'predicted_revenue_2026': adjusted_prediction,
                    'seasonality_adjustment': seasonality_factor
                })
        
        predictions_df = pd.DataFrame(scenarios)
        
        # Resumo total
        total_2025 = predictions_df['predicted_revenue_2025'].sum()
        total_2026 = predictions_df['predicted_revenue_2026'].sum()
        
        summary = {
            'total_predicted_2025': total_2025,
            'total_predicted_2026': total_2026,
            'change_percentage': ((total_2026 - total_2025) / total_2025) * 100,
            'detailed_predictions': predictions_df,
            'seasonality_factor_used': seasonality_factor
        }
        
        return summary
    
    def analyze_price_elasticity(self) -> Dict:
        """Analisa elasticidade de preço baseada nos dados."""
        # Calcula preço médio por categoria
        price_analysis = self.sales_data.groupby('ticket_category').agg({
            'final_value': ['mean', 'std', 'count'],
            'quantity': 'sum'
        }).round(2)
        
        price_analysis.columns = ['avg_price', 'price_std', 'transactions', 'total_quantity']
        price_analysis = price_analysis.reset_index()
        
        # Simula elasticidade (simplificado)
        elasticity_scenarios = []
        
        for _, row in price_analysis.iterrows():
            category = row['ticket_category']
            base_price = row['avg_price']
            base_quantity = row['total_quantity']
            
            # Simula variações de preço
            for price_change in [-0.2, -0.1, 0, 0.1, 0.2]:
                new_price = base_price * (1 + price_change)
                
                # Elasticidade assumida (simplificada)
                elasticity = -1.2  # Demanda elástica típica para entretenimento
                quantity_change = elasticity * price_change
                new_quantity = base_quantity * (1 + quantity_change)
                new_revenue = new_price * new_quantity
                
                elasticity_scenarios.append({
                    'category': category,
                    'price_change_pct': price_change * 100,
                    'new_price': new_price,
                    'new_quantity': new_quantity,
                    'new_revenue': new_revenue,
                    'revenue_change_pct': ((new_revenue - (base_price * base_quantity)) / 
                                         (base_price * base_quantity)) * 100
                })
        
        elasticity_df = pd.DataFrame(elasticity_scenarios)
        
        return {
            'price_analysis': price_analysis,
            'elasticity_scenarios': elasticity_df,
            'recommendations': self._generate_pricing_recommendations(elasticity_df)
        }
    
    def _generate_pricing_recommendations(self, elasticity_df: pd.DataFrame) -> List[str]:
        """Gera recomendações de precificação."""
        recommendations = []
        
        # Analisa por categoria
        for category in elasticity_df['category'].unique():
            cat_data = elasticity_df[elasticity_df['category'] == category]
            
            # Encontra preço ótimo (máxima receita)
            optimal_row = cat_data.loc[cat_data['new_revenue'].idxmax()]
            
            recommendations.append(
                f"📊 {category}: Preço ótimo com {optimal_row['price_change_pct']:.0f}% "
                f"de mudança (R$ {optimal_row['new_price']:.2f})"
            )
        
        return recommendations
    
    def create_demand_forecast(self, months_ahead: int = 12) -> pd.DataFrame:
        """Cria previsão de demanda para os próximos meses."""
        # Dados base históricos
        monthly_base = self.sales_data.groupby(
            self.sales_data['birth_date'].dt.month
        )['final_value'].sum().mean()
        
        # Cria série temporal futura
        future_dates = pd.date_range(
            start='2026-01-01',
            periods=months_ahead,
            freq='M'
        )
        
        forecast_data = []
        
        for date in future_dates:
            month = date.month
            
            # Sazonalidade simples (baseada em padrões típicos de eventos)
            seasonal_factors = {
                1: 0.7,   # Janeiro - pós-festa
                2: 0.8,   # Fevereiro
                3: 0.9,   # Março
                4: 1.0,   # Abril
                5: 1.1,   # Maio
                6: 1.2,   # Junho - preparação férias
                7: 1.4,   # Julho - férias escolares ★
                8: 1.3,   # Agosto
                9: 1.0,   # Setembro
                10: 1.2,  # Outubro - evento original
                11: 1.1,  # Novembro
                12: 0.9   # Dezembro
            }
            
            seasonal_factor = seasonal_factors.get(month, 1.0)
            
            # Predição com variação aleatória
            base_demand = monthly_base * seasonal_factor
            
            # Adiciona tendência de crescimento
            growth_rate = 0.05  # 5% ao ano
            months_from_start = (date.year - 2026) * 12 + date.month
            growth_factor = (1 + growth_rate) ** (months_from_start / 12)
            
            forecast_demand = base_demand * growth_factor
            
            forecast_data.append({
                'date': date,
                'month': month,
                'seasonal_factor': seasonal_factor,
                'forecast_revenue': forecast_demand,
                'confidence_interval_lower': forecast_demand * 0.8,
                'confidence_interval_upper': forecast_demand * 1.2
            })
        
        return pd.DataFrame(forecast_data)
    
    def save_model(self, filepath: str = "outputs/sales_model.pkl"):
        """Salva o modelo treinado."""
        if self.sales_model is None:
            raise ValueError("Nenhum modelo para salvar.")
        
        model_data = {
            'model': self.sales_model,
            'scaler': self.scaler,
            'label_encoders': self.label_encoders
        }
        
        joblib.dump(model_data, filepath)
        return f"Modelo salvo em {filepath}"
    
    def load_model(self, filepath: str = "outputs/sales_model.pkl"):
        """Carrega modelo salvo."""
        model_data = joblib.load(filepath)
        
        self.sales_model = model_data['model']
        self.scaler = model_data['scaler'] 
        self.label_encoders = model_data['label_encoders']
        
        return "Modelo carregado com sucesso"