import math
from typing import Set
from src.main import OTT, Usage, PlanQuote, Plan # Import necessary classes from main.py

class BasicLite(Plan):
    def __init__(self):
        super().__init__("Basic Lite", 249, 28)

    def get_ott_bundle(self) -> Set[OTT]:
        return set()

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        included_data_mb_per_day = 1 * 1024 # 1 GB per day
        included_data_mb = self._normalize_to_30_days(included_data_mb_per_day * self.validity_days) # Total data for 30 days
        data_overage_mb = max(0, usage.data_mb - included_data_mb)
        data_overage_cost = math.ceil(data_overage_mb / 10) * 0.70
        
        included_voice_mins_per_day = 100 / self.validity_days # Daily average
        included_voice_mins = self._normalize_to_30_days(100) # Total for 30 days
        voice_overage_mins = max(0, usage.voice_mins - included_voice_mins)
        voice_overage_cost = voice_overage_mins * 0.75
        sms_overage_cost = usage.sms_count * 0.20 # BasicLite has no free SMS quota

        return PlanQuote(
            plan_name=self.name,
            rental_30d=rental_30d,
            data_overage_cost=data_overage_cost,
            voice_overage_cost=voice_overage_cost,
            sms_overage_cost=sms_overage_cost,
        )

class Saver30(Plan):
    def __init__(self):
        super().__init__("Saver 30", 499, 30)

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.HOTSTAR}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        included_data_mb_per_day = 1.5 * 1024 # 1.5 GB per day
        included_data_mb = self._normalize_to_30_days(included_data_mb_per_day * self.validity_days)
        data_overage_mb = max(0, usage.data_mb - included_data_mb)
        data_overage_cost = math.ceil(data_overage_mb / 10) * 0.70
        
        included_voice_mins = self._normalize_to_30_days(300)
        voice_overage_mins = max(0, usage.voice_mins - included_voice_mins)
        voice_overage_cost = voice_overage_mins * 0.75
        
        included_sms = self._normalize_to_30_days(100)
        sms_overage_count = max(0, usage.sms_count - included_sms)
        sms_overage_cost = sms_overage_count * 0.20

        return PlanQuote(self.name, rental_30d, data_overage_cost, voice_overage_cost, sms_overage_cost)

class UnlimitedTalk30(Plan):
    def __init__(self):
        super().__init__("Unlimited Talk 30", 650, 30)

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.SPOTIFY}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        included_data_mb = self._normalize_to_30_days(5 * 1024) # This is already for 30 days, so normalization might be redundant if validity_days is 30
        data_overage_mb = max(0, usage.data_mb - included_data_mb)
        data_overage_cost = math.ceil(data_overage_mb / 10) * 0.70
        voice_overage_cost = 0 # Unlimited
        sms_overage_cost = 0 # Unlimited

        return PlanQuote(self.name, rental_30d, data_overage_cost, voice_overage_cost, sms_overage_cost)

class DataMax20(Plan):
    def __init__(self):
        super().__init__("Data Max 20", 749, 20)

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.HOTSTAR}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        data_overage_cost = 0 # Unlimited Data
        
        included_voice_mins = self._normalize_to_30_days(100)
        voice_overage_mins = max(0, usage.voice_mins - included_voice_mins)
        voice_overage_cost = voice_overage_mins * 0.75
        sms_overage_cost = 0 # Unlimited SMS

        return PlanQuote(self.name, rental_30d, data_overage_cost, voice_overage_cost, sms_overage_cost)

class StudentStream56(Plan):
    def __init__(self):
        super().__init__("Student Stream 56", 435, 30) 

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.SPOTIFY}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        included_data_mb_per_day = 2 * 1024 # 2 GB per day
        included_data_mb = self._normalize_to_30_days(included_data_mb_per_day * self.validity_days)
        data_overage_mb = max(0, usage.data_mb - included_data_mb)
        data_overage_cost = math.ceil(data_overage_mb / 10) * 0.70
        
        included_voice_mins = self._normalize_to_30_days(300)
        voice_overage_mins = max(0, usage.voice_mins - included_voice_mins)
        voice_overage_cost = voice_overage_mins * 0.75
        
        included_sms = self._normalize_to_30_days(200)
        sms_overage_count = max(0, usage.sms_count - included_sms)
        sms_overage_cost = sms_overage_count * 0.20

        return PlanQuote(self.name, rental_30d, data_overage_cost, voice_overage_cost, sms_overage_cost)

class FamilyShare30(Plan):
    def __init__(self):
        super().__init__("Family Share 30", 500, 28)

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.AMAZON_PRIME}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        included_data_mb = self._normalize_to_30_days(50 * 1024)
        data_overage_mb = max(0, usage.data_mb - included_data_mb)
        data_overage_cost = math.ceil(data_overage_mb / 10) * 0.70
        
        included_voice_mins = self._normalize_to_30_days(1000)
        voice_overage_mins = max(0, usage.voice_mins - included_voice_mins)
        voice_overage_cost = voice_overage_mins * 0.60
        
        included_sms = self._normalize_to_30_days(500)
        sms_overage_count = max(0, usage.sms_count - included_sms)
        sms_overage_cost = sms_overage_count * 0.20

        return PlanQuote(self.name, rental_30d, data_overage_cost, voice_overage_cost, sms_overage_cost)

class DataMaxPlus30(Plan):
    def __init__(self):
        super().__init__("Data Max Plus 30", 1499, 30)

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.AMAZON_PRIME, OTT.HOTSTAR}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        rental_30d = self._normalize_to_30_days(self.base_cost)
        data_overage_cost = 0 # Unlimited Data
        
        included_voice_mins = self._normalize_to_30_days(300)
        voice_overage_mins = max(0, usage.voice_mins - included_voice_mins)
        voice_overage_cost = voice_overage_mins * 0.75
        
        included_sms = self._normalize_to_30_days(200)
        sms_overage_count = max(0, usage.sms_count - included_sms)
        sms_overage_cost = sms_overage_count * 0.20

        return PlanQuote(self.name, rental_30d, data_overage_cost, voice_overage_cost, sms_overage_cost)

class PremiumUltra30(Plan):
    def __init__(self):
        super().__init__("Premium Ultra 30", 2999, 30)

    def get_ott_bundle(self) -> Set[OTT]:
        return {OTT.NETFLIX, OTT.AMAZON_PRIME, OTT.HOTSTAR, OTT.SPOTIFY}

    def calculate_quote(self, usage: Usage) -> PlanQuote:
        return PlanQuote(
            plan_name=self.name,
            rental_30d=self._normalize_to_30_days(self.base_cost),
            data_overage_cost=0, # Unlimited
            voice_overage_cost=0, # Unlimited
            sms_overage_cost=0, # Unlimited
        )