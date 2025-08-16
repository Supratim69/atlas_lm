
# 📘 README.md — Atlas‑LM

## 🚀 Project Synapse: Atlas‑LM
**Atlas‑LM** is an **LLM‑powered last‑mile delivery coordinator** built with **LangGraph** and **Gemini 2.5 Flash**.  
It autonomously resolves complex delivery disruptions by reasoning about natural‑language scenarios, selecting the right tools, and executing multi‑step plans.  

This project was built as part of the **Campus Hackathon – Problem Spaces** challenge.

---

## 📖 Problem
Last‑mile delivery is plagued by unpredictable disruptions:
- Sudden traffic jams
- Wrong or unavailable addresses
- Overloaded merchants
- Packaging disputes at the doorstep

Rule‑based systems fail in these cases. Human‑like reasoning is needed.

---

## 🌟 Vision
Atlas‑LM acts as an **autonomous coordinator**:
1. Reads a disruption scenario in plain English.
2. Reasons about the situation.
3. Chooses the right tools (simulated APIs).
4. Executes a multi‑step plan.
5. Explains its reasoning and actions.

---

## 🛠️ Tech Stack
- **LLM**: Gemini 2.5 Flash (via `langchain-google-genai`)
- **Agent Framework**: LangGraph (future‑proof, structured execution)
- **Language**: Python 3.10+
- **Environment**: CLI (with Sandbox Mode for custom scenarios)

---

## 📂 Project Structure
```
Atlas/
│
├── tools.py          # All 17 tools (GrabCar, GrabFood, GrabMart, GrabExpress)
├── atlaslm_cli.py        # CLI app with scenario loader + Sandbox
├── scenarios/            # Predefined disruption scenarios
│   ├── grabcar_sudden_traffic.txt
│   ├── grabexpress_recipient_unavailable.txt
│   ├── grabfood_overloaded_restaurant.txt
│   └── grabmart_damaged_packaging.txt
├── .env                  # API key (not committed)
├── requirements.txt      # Dependencies
└── README.md             # Documentation
```

---

## ⚙️ Setup

1. **Clone repo**
   ```bash
   git clone https://github.com/Supratim69/atlas_lm.git
   cd Atlas
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Mac/Linux
   .venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**  
   Create a `.env` file:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

---

## ▶️ Running Atlas‑LM

```bash
python atlaslm_cli.py
```

You’ll see:

```
Available Scenarios:
1. grabcar sudden traffic
2. grabexpress recipient unavailable
3. grabfood overloaded restaurant
4. grabmart damaged packaging
5. [Sandbox Mode] Enter your own scenario
```

- Pick a number to run a predefined scenario.  
- Or choose **Sandbox Mode** to type your own disruption.

---

## 🧰 Tools

Atlas‑LM uses **17 simulated tools** (mock logistics APIs):

### GrabCar
- `check_traffic(route)`
- `calculate_alternative_route(start, end)`
- `notify_passenger_and_driver(message)`
- `check_flight_status(flight_number)`

### GrabFood
- `get_merchant_status(merchant_id)`
- `notify_customer(message)`
- `re_route_driver(driver_id, new_route)`
- `get_nearby_merchants(location)`

### GrabMart
- `initiate_mediation_flow(order_id)`
- `collect_evidence(evidence)`
- `analyze_evidence(evidence)`
- `issue_instant_refund(order_id)`
- `exonerate_driver(driver_id)`
- `log_merchant_packaging_feedback(merchant_id, feedback)`

### GrabExpress
- `contact_recipient_via_chat(recipient_id)`
- `suggest_safe_drop_off(location)`
- `find_nearby_locker(location)`

---

## 🧪 Example Run

**Scenario: GrabCar – Sudden Traffic**

```
=== Final Output ===
An alternative route has been identified via River Road, with an ETA of 25 minutes. Both the passenger and driver have been notified. Flight FLT_789 is delayed by 30 minutes.

=== Reasoning Summary ===
calculate_alternative_route → Output: Alternative route via River Road: ETA 25 min.
notify_passenger_and_driver → Output: Passenger & driver notified: A new route has been identified to avoid traffic. We will update you on the new ETA shortly.
check_flight_status → Output: Flight FLT_789 is delayed by 30 minutes.
```

---

## 🎯 Design Choices
- **LangGraph over LangChain**: avoids deprecation warnings, structured execution, future‑proof.
- **Gemini 2.5 Flash**: fast, cost‑effective, strong reasoning.
- **Sandbox Mode**: lets users test arbitrary disruptions.
- **Reasoning Summary**: transparent chain‑of‑thought (tools + outputs).

---

## ✅ Hackathon Deliverables
- CLI proof‑of‑concept ✅
- Transparent reasoning summary ✅
- At least 2 complex scenarios solved ✅ (we solved 4)
- Documented codebase ✅


