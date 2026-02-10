from abc import ABC, abstractmethod
from typing import List,Dict,Any

class Report(ABC):
    """Абстратный класс для отчетов"""
    @abstractmethod
    def generate(self,data:List[Dict[str,Any]])->List[tuple]:
        """generate the report"""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Возвращает имя отчета"""
        pass


class AverageGDPReport(Report):
    """Отчет со средним ВВП по странам"""
    
    def generate(self, data: List[Dict[str, Any]]) -> List[tuple]:
        """Расчет среднего ВВП по странам"""
        country_stats = {}

        for row in data:
            country = row['country']
            try:
                gdp = float(row['gdp'])
            except (ValueError,KeyError):
                continue
            if country not in country_stats:
                country_stats[country] = {'sum':0,'count':0}

            country_stats[country]['sum'] +=gdp
            country_stats[country]['count'] +=1

        result = []
        for country, stats in country_stats.items():
            if stats['count'] >0:
                avg_gdp = round(stats['sum']/stats['count'],2)
                result.append((country,avg_gdp))

        result.sort(key=lambda x: x[1], reverse=True)
        return result
    
    def get_name(self):
        return 'average-gdp'
    
