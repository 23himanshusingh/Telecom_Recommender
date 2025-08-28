import pytest
from src.main import PlanRecommender, Usage, OTTRequirement, OTT
from src.plans import BasicLite, Saver30, UnlimitedTalk30, DataMax20, StudentStream56, FamilyShare30, DataMaxPlus30, PremiumUltra30

class TestPlanRecommender:
    @pytest.fixture
    def recommender(self):
        available_plans = [
            BasicLite(),
            Saver30(),
            UnlimitedTalk30(),
            DataMax20(),
            StudentStream56(),
            FamilyShare30(),
            DataMaxPlus30(),
            PremiumUltra30(),
        ]
        return PlanRecommender(available_plans)

    def test_recommend_power_user(self, recommender):
        usage = Usage(voice_mins=650, sms_count=300, data_mb=40 * 1024)  # 40 GB
        ott_req = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.HOTSTAR})
        recommender.recommend(usage, ott_req)  # Check console output for expected plan

    def test_recommend_student_user(self, recommender):
        usage = Usage(voice_mins=150, sms_count=50, data_mb=50 * 1024)  # 50 GB
        ott_req = OTTRequirement(services={OTT.SPOTIFY})
        recommender.recommend(usage, ott_req)  # Check console output for expected plan

    def test_recommend_basic_user(self, recommender):
        usage = Usage(voice_mins=200, sms_count=120, data_mb=25 * 1024)  # 25 GB
        ott_req = OTTRequirement(services=set())
        recommender.recommend(usage, ott_req)  # Check console output for expected plan

    def test_no_plans_meeting_requirements(self, recommender):
        usage = Usage(voice_mins=100, sms_count=50, data_mb=10 * 1024)  # 10 GB
        ott_req = OTTRequirement(services={OTT.NETFLIX})  # No plan includes Netflix
        recommender.recommend(usage, ott_req)  # Expect no plans found message

    def test_multiple_ott_requirements(self, recommender):
        usage = Usage(voice_mins=300, sms_count=100, data_mb=30 * 1024)  # 30 GB
        ott_req = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.SPOTIFY})
        recommender.recommend(usage, ott_req)  # Check console output for expected plan