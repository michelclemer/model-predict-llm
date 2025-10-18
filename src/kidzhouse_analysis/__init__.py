"""
Análise preditiva e estratégias de ativação - Kidzhouse Festival
================================================================

Pacote para análise de dados históricos do Kidzhouse Festival 2025
e previsão de estratégias para 2026.

Módulos principais:
- data_loader: Carregamento e limpeza de dados
- exploratory_analysis: Análise exploratória
- predictive_model: Modelos preditivos  
- segmentation: Segmentação de público
- visualizations: Visualizações e dashboards
"""

__version__ = "0.1.0"
__author__ = "Data Science Study"

from .data_loader import DataLoader
from .exploratory_analysis import ExploratoryAnalysis
from .predictive_model import PredictiveModel
from .segmentation import CustomerSegmentation
from .visualizations import DataVisualizer

__all__ = [
    "DataLoader",
    "ExploratoryAnalysis", 
    "PredictiveModel",
    "CustomerSegmentation",
    "DataVisualizer"
]