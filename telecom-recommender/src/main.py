import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum, auto
from typing import List, Optional, Set
from src.plans import BasicLite, Saver30, UnlimitedTalk30, DataMax20, StudentStream56, FamilyShare30, DataMaxPlus30, PremiumUltra30 # Import concrete plans

# --- Domain Model: Enums and Dataclasses ---

class OTT(Enum):
    NETFLIX = auto()
    AMAZON_PRIME = auto()
    HOTSTAR = auto()
    SPOTIFY = auto()

@dataclass
class Usage:
    voice_mins: int
    sms_count: int
    data_mb: int

@dataclass
class OTTRequirement:
    services: Set[OTT]

@dataclass
class PlanQuote:
    plan_name: str
    rental_30d: float
    data_overage_cost: float
    voice_overage_cost: float
    sms_overage_cost: float

    @property
    def total_cost(self) -> float:
        return self.rental_30d + self.data_overage_cost + self.voice_overage_cost + self.sms_overage_cost

    def __str__(self) -> str:
        return (
            f"  - 30-Day Rental:      ₹{self.rental_30d:8.2f}\n"
            f"  - Data Overage:       ₹{self.data_overage_cost:8.2f}\n"
            f"  - Voice Overage:      ₹{self.voice_overage_cost:8.2f}\n"
            f"  - SMS Overage:        ₹{self.sms_overage_cost:8.2f}\n"
            f"  ----------------------------------\n"
            f"  - Total Estimated Cost: ₹{self.total_cost:8.2f}"
        )

# --- Abstract Base Class for all Plans ---

class Plan(ABC):
    def __init__(self, name: str, base_cost: float, validity_days: int):
        self.name = name
        self.base_cost = base_cost
        self.validity_days = validity_days
        if self.validity_days <= 0:
            raise ValueError("Plan validity must be positive.")

    def _normalize_to_30_days(self, value: float) -> float:
        # Normalizes a value (cost or quota) from the plan's validity period to a 30-day equivalent.
        return (value / self.validity_days) * 30

    @abstractmethod
    def get_ott_bundle(self) -> Set[OTT]:
        pass

    @abstractmethod
    def calculate_quote(self, usage: Usage) -> PlanQuote:
        pass

# --- Recommendation Engine ---

class PlanRecommender:
    def __init__(self, all_plans: List[Plan]):
        self.all_plans = all_plans

    def recommend(self, usage: Usage, ott_req: OTTRequirement) -> None:
        print("--- Customer Requirements ---")
        print(f"Voice: {usage.voice_mins} mins, SMS: {usage.sms_count}, Data: {usage.data_mb / 1024:.2f} GB")
        if ott_req.services:
            print(f"Required OTTs: {', '.join(s.name for s in ott_req.services)}")
        else:
            print("Required OTTs: None")
        print("\n--- Plan Analysis ---")

        eligible_plans = [
            p for p in self.all_plans
            if ott_req.services.issubset(p.get_ott_bundle())
        ]

        if not eligible_plans:
            print("\nNo plans found that meet your OTT requirements.")
            return

        quotes = [p.calculate_quote(usage) for p in eligible_plans]
        quote_plan_map = {q.plan_name: p for q, p in zip(quotes, eligible_plans)}
        
        # Sort by total cost (ascending), then by number of OTTs (descending for tie-breaking)
        quotes.sort(key=lambda q: (q.total_cost, -len(quote_plan_map[q.plan_name].get_ott_bundle())))

        print("Comparing all eligible plans:")
        for quote in quotes:
            print(f"\nPlan: {quote.plan_name}")
            print(quote)

        best_quote = quotes[0]
        print("\n--- Recommendation ---")
        print(f"🏆 Best Plan: {best_quote.plan_name} at an estimated ₹{best_quote.total_cost:.2f} for 30 days.")
        print("Reason: It is the cheapest plan that meets all your OTT requirements.")

# --- Main Execution ---

if __name__ == "__main__":
    available_plans: List[Plan] = [
        BasicLite(),
        Saver30(),
        UnlimitedTalk30(),
        DataMax20(),
        StudentStream56(),
        FamilyShare30(),
        DataMaxPlus30(),
        PremiumUltra30(),
    ]

    print("=====================================================")
    print("            SCENARIO 1: Power User")
    print("=====================================================")
    customer_usage_1 = Usage(voice_mins=650, sms_count=300, data_mb=40 * 1024)
    customer_ott_req_1 = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.HOTSTAR})
    
    recommender = PlanRecommender(available_plans)
    recommender.recommend(customer_usage_1, customer_ott_req_1)
    print("\n\n")

    print("=====================================================")
    print("            SCENARIO 2: Student User")
    print("=====================================================")
    customer_usage_2 = Usage(voice_mins=150, sms_count=50, data_mb=50 * 1024)
    customer_ott_req_2 = OTTRequirement(services={OTT.SPOTIFY})

    recommender.recommend(customer_usage_2, customer_ott_req_2)
    print("\n\n")
    
    print("=====================================================")
    print("            SCENARIO 3: Basic User")
    print("=====================================================")
    customer_usage_3 = Usage(voice_mins=200, sms_count=120, data_mb=25 * 1024)
    customer_ott_req_3 = OTTRequirement(services=set())

    recommender.recommend(customer_usage_3, customer_ott_req_3)