from main import PlanRecommender, Usage, OTTRequirement, OTT
from plans import BasicLite, Saver30, UnlimitedTalk30, DataMax20, StudentStream56, FamilyShare30, DataMaxPlus30, PremiumUltra30

def print_recommendation(case_name: str, usage: Usage, ott_req: OTTRequirement, recommender: PlanRecommender):
    print(f"=== {case_name} ===")
    print(f"Usage: {usage}")
    print("OTT Requirement:", [ott.name for ott in ott_req.services])
    recommended_quote = recommender.recommend(usage, ott_req)
    if recommended_quote:
        print("Recommended Plan:")
        print(recommended_quote)
    else:
        print("No eligible plans found")
    print("=" * 40 + "\n")

if __name__ == "__main__":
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
    recommender = PlanRecommender(available_plans)

    # Case 1: Power User
    power_user_usage = Usage(voice_mins=650, sms_count=300, data_mb=40 * 1024)  # 40 GB
    power_user_ott = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.HOTSTAR})
    print_recommendation("Power User", power_user_usage, power_user_ott, recommender)

    # Case 2: Student User
    student_usage = Usage(voice_mins=150, sms_count=50, data_mb=50 * 1024)  # 50 GB
    student_ott = OTTRequirement(services={OTT.SPOTIFY})
    print_recommendation("Student User", student_usage, student_ott, recommender)

    # Case 3: Basic User
    basic_usage = Usage(voice_mins=200, sms_count=120, data_mb=25 * 1024)  # 25 GB
    basic_ott = OTTRequirement(services=set())
    print_recommendation("Basic User", basic_usage, basic_ott, recommender)

    # Case 4: No Eligible Plan (e.g. required OTT not available in any plan)
    no_plan_usage = Usage(voice_mins=100, sms_count=50, data_mb=10 * 1024)  # 10 GB
    no_plan_ott = OTTRequirement(services={OTT.NETFLIX})
    print_recommendation("No Eligible Plan", no_plan_usage, no_plan_ott, recommender)

    # Case 5: Multiple OTT Requirements
    multiple_ott_usage = Usage(voice_mins=300, sms_count=100, data_mb=30 * 1024)  # 30 GB
    multiple_ott_req = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.SPOTIFY})
    print_recommendation("Multiple OTT Requirements", multiple_ott_usage, multiple_ott_req, recommender)