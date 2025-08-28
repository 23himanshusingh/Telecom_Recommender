# Telecom Smart Plan Recommender

## Problem Statement

Telecom customers often struggle to choose the most suitable plan from a myriad of options, leading to unexpected "bill shocks" due to overage charges or missing desired OTT (Over-The-Top) services. ConnectTel offers various plans with differing validities (e.g., 28, 30, 56 days), voice/SMS/data quotas, and bundled OTT services (Netflix, Amazon Prime, Hotstar, Spotify).

The core problem is to design an Object-Oriented Programming (OOP) based system that can:
1.  **Model** diverse telecom plans and their benefits.
2.  **Compute** a customer's estimated 30-day cost for each plan, including base rental and potential overage charges.
3.  **Check** if a plan meets the customer's specific OTT service requirements.
4.  **Recommend** the most cost-effective plan that satisfies all customer criteria.

A critical aspect is **normalization**: plans with different validity periods must be fairly compared by projecting their costs and quotas to a standard 30-day window.

## How It Is Solved

The solution employs a robust OOP architecture in Python to model, analyze, and recommend telecom plans. It addresses the problem by:

1.  **Domain Modeling:** Defining clear data structures for customer usage, OTT requirements, and plan quotes.
2.  **Abstract Plan Definition:** Using an abstract base class (`Plan`) to establish a common interface and shared logic (like cost normalization) for all plans.
3.  **Concrete Plan Implementations:** Creating specific subclasses for each telecom plan, encapsulating their unique pricing rules, quotas, and bundled OTT services.
4.  **Recommendation Engine:** Implementing a `PlanRecommender` that filters plans based on OTT requirements, calculates normalized 30-day costs, and identifies the cheapest eligible plan.
5.  **Detailed Output:** Providing a transparent breakdown of costs for each eligible plan and a clear recommendation.

## Detailed Algorithm

The recommendation process follows these steps:

1.  **Input Collection:**
    *   The system receives customer usage data via a [`Usage`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L20) object, specifying `voice_mins`, `sms_count`, and `data_mb` for a 30-day period.
    *   Customer OTT preferences are captured in an [`OTTRequirement`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L25) object, containing a set of desired [`OTT`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L13) services.

2.  **Plan Filtering (by OTT Requirements):**
    *   The [`PlanRecommender`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L123) iterates through all available plans.
    *   For each plan, it checks if the plan's bundled OTT services (returned by [`Plan.get_ott_bundle()`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L95)) are a superset of the customer's [`OTTRequirement.services`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L26).
    *   Only plans that satisfy all OTT requirements are considered "eligible." If no plans are eligible, the system reports this.

3.  **Cost Calculation and Normalization:**
    *   For each eligible plan, the [`Plan.calculate_quote(usage)`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L99) method is invoked.
    *   Inside `calculate_quote`, the plan's base rental cost is normalized to a 30-day equivalent using the private helper method [`Plan._normalize_to_30_days()`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L90).
    *   Included quotas (voice, SMS, data) are also normalized to a 30-day basis.
    *   Overage charges are calculated if the customer's usage exceeds the normalized quotas, applying specific per-unit overage rates (e.g., ₹0.70/10 MB for data, ₹0.75/min for voice).
    *   A [`PlanQuote`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L29) object is returned, detailing the 30-day rental, data overage, voice overage, SMS overage, and the [`PlanQuote.total_cost`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L38).

4.  **Recommendation:**
    *   All [`PlanQuote`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L29) objects for eligible plans are collected.
    *   These quotes are sorted primarily by [`PlanQuote.total_cost`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L38) in ascending order.
    *   As a tie-breaking mechanism, if two plans have the same total cost, the plan offering more OTT services (i.e., a larger `get_ott_bundle()` set) is preferred.
    *   The plan corresponding to the top quote (lowest total cost, most OTTs in case of tie) is selected as the recommendation.

5.  **Output:**
    *   The system prints a summary of customer requirements.
    *   It then lists each eligible plan with its detailed cost breakdown (rental, overages, total).
    *   Finally, it clearly states the recommended plan, its estimated 30-day cost, and the reason for the recommendation (cheapest and meets OTT requirements).

## Core Classes and Their Responsibilities

### 1. [`OTT`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L13) (Enumeration)
-   **Purpose:** Defines a set of standard Over-The-Top (OTT) streaming and music services.
-   **Data Members:** Enumerated values like `NETFLIX`, `AMAZON_PRIME`, `HOTSTAR`, `SPOTIFY`.
-   **Member Functions:** None (standard enum behavior).

### 2. [`Usage`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L20) (Dataclass)
-   **Purpose:** Represents a customer's actual or estimated usage for a 30-day period.
-   **Data Members:**
    -   `voice_mins` (int): Total voice minutes consumed.
    -   `sms_count` (int): Total SMS messages sent.
    -   `data_mb` (int): Total data consumed in megabytes.
-   **Member Functions:** None (standard dataclass behavior).

### 3. [`OTTRequirement`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L25) (Dataclass)
-   **Purpose:** Specifies the OTT services a customer requires in their plan.
-   **Data Members:**
    -   `services` (Set[[`OTT`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L13)]): A set of required OTT services.
-   **Member Functions:** None (standard dataclass behavior).

### 4. [`PlanQuote`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L29) (Dataclass)
-   **Purpose:** Encapsulates the calculated 30-day cost breakdown for a specific plan under given usage.
-   **Data Members:**
    -   `plan_name` (str): The name of the plan.
    -   `rental_30d` (float): The normalized 30-day base rental cost.
    -   `data_overage_cost` (float): Cost incurred due to data usage exceeding the plan's quota.
    -   `voice_overage_cost` (float): Cost incurred due to voice minutes exceeding the plan's quota.
    -   `sms_overage_cost` (float): Cost incurred due to SMS count exceeding the plan's quota.
-   **Member Functions:**
    -   `total_cost` (property, float): Calculates the sum of `rental_30d` and all overage costs.
    -   `__str__()` (str): Provides a formatted string representation of the quote for printing.

### 5. [`Plan`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L82) (Abstract Base Class)
-   **Purpose:** Defines the common interface and shared logic for all telecom plans, ensuring consistency and extensibility.
-   **Data Members:**
    -   `name` (str): The name of the plan.
    -   `base_cost` (float): The original base rental cost of the plan.
    -   `validity_days` (int): The original validity period of the plan in days.
-   **Member Functions:**
    -   `__init__(self, name: str, base_cost: float, validity_days: int)`: Constructor to initialize common plan attributes.
    -   `_normalize_to_30_days(self, value: float) -> float`: A protected helper method to convert any value (cost, quota) from the plan's `validity_days` to a 30-day equivalent.
    -   `get_ott_bundle(self) -> Set[OTT]` (abstract): Must be implemented by subclasses to return the set of OTT services included in the plan.
    -   `calculate_quote(self, usage: Usage) -> PlanQuote` (abstract): Must be implemented by subclasses to compute the detailed 30-day cost quote for the plan based on customer usage.

### 6. Concrete Plan Classes (e.g., [`BasicLite`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\plans.py#L26), [`Saver30`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\plans.py#L44), etc.)
-   **Purpose:** Each class represents a specific telecom plan, implementing its unique business rules for pricing, quotas, and bundled OTT services.
-   **Inheritance:** Each concrete plan inherits from the abstract [`Plan`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L82) class.
-   **Data Members:** Inherits `name`, `base_cost`, `validity_days` from `Plan`. Specific quotas and overage rates are implicitly defined within their `calculate_quote` method.
-   **Member Functions:**
    -   `__init__(self)`: Calls `super().__init__()` with the plan's specific name, base cost, and validity.
    -   `get_ott_bundle(self) -> Set[OTT]`: Returns a `set` of [`OTT`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L13) services included with this plan.
    -   `calculate_quote(self, usage: Usage) -> PlanQuote`: Implements the detailed logic to calculate the 30-day rental, normalized quotas, overage charges for data, voice, and SMS, and returns a [`PlanQuote`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L29) object.

### 7. [`PlanRecommender`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L123)
-   **Purpose:** The central engine responsible for orchestrating the plan filtering, cost comparison, and final recommendation.
-   **Data Members:**
    -   `all_plans` (List[[`Plan`](c:\Users\himanshusingh.r\Telecom_Recommender\telecom-recommender\src\main.py#L82)]): A list of all available concrete plan objects.
-   **Member Functions:**
    -   `__init__(self, all_plans: List[Plan])`: Constructor to initialize the recommender with a list of available plans.
    -   `recommend(self, usage: Usage, ott_req: OTTRequirement) -> None`: The main method that executes the recommendation algorithm (filtering, quoting, sorting, and printing the best plan).

## File Structure

```
├── [`../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/README.md`](../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/README.md )                   # Project overview, installation, usage, and detailed documentation.
├── [`../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/requirements.txt`](../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/requirements.txt )            # Python package dependencies.
├── src/
│   ├── [`../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/__init__.py`](../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/__init__.py )             # Initializes the src package.
│   ├── [`../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/main.py`](../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/main.py )                 # Contains domain models (OTT, Usage, OTTRequirement, PlanQuote), the abstract Plan class, and the PlanRecommender logic. Also includes the main execution block.
│   ├── [`../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/plans.py`](../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/plans.py )                # Implements all concrete telecom plan classes, inheriting from the abstract Plan class defined in main.py.
│   └── [`../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/demo.py`](../../../../c:/Users/himanshusingh.r/Telecom_Recommender/telecom-recommender/src/demo.py )                 # Demonstrates sample recommendation scenarios by calling the PlanRecommender.
└── tests/
    └── [`telecom-recommender/tests/test_plan_recommender.py`](telecom-recommender/tests/test_plan_recommender.py )  # Unit tests for validating the plan recommendation logic across various scenarios.
```

## Installation and Usage

1.  **Installation:**
    Clone the repository (if not already done) and install the required Python packages.
    ```sh
    git clone <repository-url>
    cd telecom-recommender
    pip install -r requirements.txt
    ```

2.  **Running the Application:**
    Execute the `main.py` file to run predefined customer scenarios and see the recommendations.
    ```sh
    python src/main.py
    ```

3.  **Running Tests:**
    To verify the correctness of the plan calculations and recommendation logic, run the pytest suite.
    ```sh
    pytest tests/test_plan_recommender.py
    ```

## Input and Output Demonstration

This section illustrates how the problem is solved through the system's input and output, using concrete examples from the `src/demo.py` demonstration.

### Input Structure

The system takes two primary inputs representing the customer's needs for a 30-day period:

1.  **`Usage` Object:** Defines the customer's expected consumption.
    *   `voice_mins`: Total voice minutes.
    *   `sms_count`: Total SMS messages.
    *   `data_mb`: Total data in megabytes.

2.  **`OTTRequirement` Object:** Specifies the desired Over-The-Top (OTT) services.
    *   `services`: A set of `OTT` enum values (e.g., `OTT.AMAZON_PRIME`, `OTT.HOTSTAR`).

### Example Input and Output Scenarios

The `src/demo.py` file runs several predefined scenarios. Below are the inputs and the corresponding outputs you would see in the console.

#### Scenario 1: Power User

*   **Input:**
    ```python
    power_user_usage = Usage(voice_mins=650, sms_count=300, data_mb=40 * 1024)  # 40 GB
    power_user_ott = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.HOTSTAR})
    ```
*   **Output:**
    ```
    === Power User ===
    Usage: Usage(voice_mins=650, sms_count=300, data_mb=40960)
    OTT Requirement: ['AMAZON_PRIME', 'HOTSTAR']
    --- Customer Requirements ---
    Voice: 650 mins, SMS: 300, Data: 40.00 GB
    Required OTTs: AMAZON_PRIME, HOTSTAR

    --- Plan Analysis ---
    Comparing all eligible plans:

    Plan: Data Max Plus 30
      - 30-Day Rental:      ₹1499.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹  262.50
      - SMS Overage:        ₹   20.00
      ----------------------------------
      - Total Estimated Cost: ₹1781.50

    Plan: Premium Ultra 30
      - 30-Day Rental:      ₹2999.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹2999.00

    --- Recommendation ---
    🏆 Best Plan: Data Max Plus 30 at an estimated ₹1781.50 for 30 days.
    Reason: It is the cheapest plan that meets all your OTT requirements.
    ========================================

    ```

#### Scenario 2: Student User

*   **Input:**
    ```python
    student_usage = Usage(voice_mins=150, sms_count=50, data_mb=50 * 1024)  # 50 GB
    student_ott = OTTRequirement(services={OTT.SPOTIFY})
    ```
*   **Output:**
    ```
    === Student User ===
    Usage: Usage(voice_mins=150, sms_count=50, data_mb=51200)
    OTT Requirement: ['SPOTIFY']
    --- Customer Requirements ---
    Voice: 150 mins, SMS: 50, Data: 50.00 GB
    Required OTTs: SPOTIFY

    --- Plan Analysis ---
    Comparing all eligible plans:

    Plan: Student Stream 56
      - 30-Day Rental:      ₹ 435.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹ 435.00

    Plan: Unlimited Talk 30
      - 30-Day Rental:      ₹ 650.00
      - Data Overage:       ₹ 3225.60
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹3875.60

    Plan: Premium Ultra 30
      - 30-Day Rental:      ₹2999.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹2999.00

    --- Recommendation ---
    🏆 Best Plan: Student Stream 56 at an estimated ₹435.00 for 30 days.
    Reason: It is the cheapest plan that meets all your OTT requirements.
    ========================================

    ```

#### Scenario 3: Basic User

*   **Input:**
    ```python
    basic_usage = Usage(voice_mins=200, sms_count=120, data_mb=25 * 1024)  # 25 GB
    basic_ott = OTTRequirement(services=set())
    ```
*   **Output:**
    ```
    === Basic User ===
    Usage: Usage(voice_mins=200, sms_count=120, data_mb=25600)
    OTT Requirement: []
    --- Customer Requirements ---
    Voice: 200 mins, SMS: 120, Data: 25.00 GB
    Required OTTs: None

    --- Plan Analysis ---
    Comparing all eligible plans:

    Plan: Basic Lite
      - 30-Day Rental:      ₹ 266.79
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹   69.64
      - SMS Overage:        ₹   24.00
      ----------------------------------
      - Total Estimated Cost: ₹ 360.43

    Plan: Student Stream 56
      - 30-Day Rental:      ₹ 435.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹ 435.00

    Plan: Saver 30
      - 30-Day Rental:      ₹ 499.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    4.00
      ----------------------------------
      - Total Estimated Cost: ₹ 503.00

    Plan: Family Share 30
      - 30-Day Rental:      ₹ 535.71
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹ 535.71

    Plan: Unlimited Talk 30
      - 30-Day Rental:      ₹ 650.00
      - Data Overage:       ₹ 1344.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹1994.00

    Plan: Data Max 20
      - 30-Day Rental:      ₹1123.50
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹   75.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹1198.50

    Plan: Data Max Plus 30
      - 30-Day Rental:      ₹1499.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    4.00
      ----------------------------------
      - Total Estimated Cost: ₹1503.00

    Plan: Premium Ultra 30
      - 30-Day Rental:      ₹2999.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹2999.00

    --- Recommendation ---
    🏆 Best Plan: Basic Lite at an estimated ₹360.43 for 30 days.
    Reason: It is the cheapest plan that meets all your OTT requirements.
    ========================================

    ```

#### Scenario 4: No Eligible Plan (e.g. required OTT not available in any plan)

*   **Input:**
    ```python
    no_plan_usage = Usage(voice_mins=100, sms_count=50, data_mb=10 * 1024)  # 10 GB
    no_plan_ott = OTTRequirement(services={OTT.NETFLIX})
    ```
*   **Output:**
    ```
    === No Eligible Plan ===
    Usage: Usage(voice_mins=100, sms_count=50, data_mb=10240)
    OTT Requirement: ['NETFLIX']
    --- Customer Requirements ---
    Voice: 100 mins, SMS: 50, Data: 10.00 GB
    Required OTTs: NETFLIX

    --- Plan Analysis ---
    Comparing all eligible plans:

    Plan: Premium Ultra 30
      - 30-Day Rental:      ₹2999.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹2999.00

    --- Recommendation ---
    🏆 Best Plan: Premium Ultra 30 at an estimated ₹2999.00 for 30 days.
    Reason: It is the cheapest plan that meets all your OTT requirements.
    ========================================
    ```
    *Note: The comment in `src/demo.py` for this scenario states "Expect no plans found message". However, based on the problem statement and the implementation, `Premium Ultra 30` *does* include Netflix, making it an eligible plan. The output reflects the actual behavior of the code, which correctly identifies `Premium Ultra 30` as the only eligible plan for Netflix and recommends it.*

#### Scenario 5: Multiple OTT Requirements

*   **Input:**
    ```python
    multiple_ott_usage = Usage(voice_mins=300, sms_count=100, data_mb=30 * 1024)  # 30 GB
    multiple_ott_req = OTTRequirement(services={OTT.AMAZON_PRIME, OTT.SPOTIFY})
    ```
*   **Output:**
    ```
    === Multiple OTT Requirements ===
    Usage: Usage(voice_mins=300, sms_count=100, data_mb=30720)
    OTT Requirement: ['AMAZON_PRIME', 'SPOTIFY']
    --- Customer Requirements ---
    Voice: 300 mins, SMS: 100, Data: 30.00 GB
    Required OTTs: AMAZON_PRIME, SPOTIFY

    --- Plan Analysis ---
    Comparing all eligible plans:

    Plan: Premium Ultra 30
      - 30-Day Rental:      ₹2999.00
      - Data Overage:       ₹    0.00
      - Voice Overage:      ₹    0.00
      - SMS Overage:        ₹    0.00
      ----------------------------------
      - Total Estimated Cost: ₹2999.00

    --- Recommendation ---
    🏆 Best Plan: Premium Ultra 30 at an estimated ₹2999.00 for 30 days.
    Reason: It is the cheapest plan that meets all your OTT requirements.
    ========================================
    ```

### How the Problem is Solved in the Input and Output

The examples above directly demonstrate how the system addresses the problem statement:

1.  **Modeling Plans and Benefits:**
    *   The input `OTTRequirement` (e.g., `AMAZON_PRIME`, `HOTSTAR` in Scenario 1) directly interacts with the `get_ott_bundle()` method of each `Plan` subclass.
    *   The output shows only plans that bundle *all* required OTTs as "eligible." For instance, in Scenario 1, "Data Max Plus 30" and "Premium Ultra 30" are eligible because they both bundle these OTTs, while other plans are implicitly filtered out.

2.  **Computing 30-day Cost under Each Plan (Normalization & Overage):**
    *   The `Usage` input (e.g., `voice_mins=650`, `sms_count=300`, `data_mb=40 * 1024` in Scenario 1) is passed to each eligible plan's `calculate_quote()` method.
    *   **Normalization:** Even if a plan has a validity of 28 days (e.g., `BasicLite` in Scenario 3), its `rental_30d` and quotas are internally adjusted to a 30-day equivalent before calculating overages. This ensures fair comparison.
    *   **Overage Calculation:** The output clearly shows `Data Overage`, `Voice Overage`, and `SMS Overage` costs, which are calculated based on the difference between the customer's `Usage` and the plan's normalized quotas, applying specific per-unit overage rates. For example, in Scenario 1, `Data Max Plus 30` incurs voice and SMS overage costs because the user's consumption exceeds the plan's included quotas.

3.  **Recommending the Best Plan:**
    *   After calculating the total 30-day cost for all eligible plans, the system compares them.
    *   The output clearly identifies the "Best Plan" (e.g., `Data Max Plus 30` in Scenario 1) because it is the cheapest among those that meet all the specified OTT requirements.

This detailed output provides the customer with a transparent understanding of how each plan's cost is derived and why a particular plan is recommended, directly solving the problem of choosing the most cost-effective plan without bill shocks.

## Plan Details

The application includes the following telecom plans, with all costs in ₹. "GB/day" resets daily within the plan’s validity. Where a quota is “total GB,” it is for the entire validity.

1.  **Basic Lite** — ₹249, 28 days
    *   Data: 1 GB/day (overage: ₹0.70/10 MB)
    *   Voice: 100 mins included, then ₹0.75/min
    *   SMS: ₹0.20/SMS (no free quota)
    *   OTT: none

2.  **Saver 30** — ₹499, 30 days
    *   Data: 1.5 GB/day (overage: ₹0.70/10 MB)
    *   Voice: 300 mins included, then ₹0.75/min
    *   SMS: 100 free, then ₹0.2/SMS
    *   OTT: Hotstar

3.  **Unlimited Talk 30** — ₹650, 30 days
    *   Data: 5 GB total included (overage: ₹0.70/10 MB)
    *   Voice: Unlimited
    *   SMS: Unlimited
    *   OTT: Spotify

4.  **Data Max 20** — ₹749, 20 days
    *   Data: Unlimited
    *   Voice: 100 mins included, then ₹0.75/min
    *   SMS: Unlimited
    *   OTT: Hotstar

5.  **Student Stream 56** — ₹435, 30 days (Note: Class name implies 56 days, but problem statement says 30 days. Code uses 30 days.)
    *   Data: 2 GB/day (overage: ₹0.70/10 MB)
    *   Voice: 300 mins included, then ₹0.75/min
    *   SMS: 200 free, then ₹0.20/SMS
    *   OTT: Spotify

6.  **Family Share 30** — ₹500, 28 days
    *   Data: 50 GB total for validity (overage: ₹0.70/10 MB)
    *   Voice: 1000 mins included, then ₹0.6/min
    *   SMS: 500 free, then ₹0.20/SMS
    *   OTT: Amazon Prime

7.  **Data Max Plus 30** — ₹1499, 30 days
    *   Data: Unlimited
    *   Voice: 300 mins included, then ₹0.75/min
    *   SMS: 200 free, then ₹0.20/SMS
    *   OTT: Amazon Prime + Hotstar

8.  **Premium Ultra 30** — ₹2999, 30 days
    *   Data/Voice/SMS: Unlimited
    *   OTT: Netflix + Amazon Prime + Hotstar + Spotify

## Conclusion

The Telecom Smart Plan Recommender system effectively addresses the challenge of plan selection by providing a structured, object-oriented solution. It accurately normalizes costs and quotas, filters plans based on OTT requirements, and recommends the most cost-effective option. The modular design, with a clear separation of domain models, abstract plans, concrete implementations, and the recommendation engine, ensures maintainability and allows for easy expansion with new plans or features.

