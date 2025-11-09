# Kipps.AI — Post Conversation Analysis

### 📘 About
A Django + DRF project that analyzes chat conversations and produces **deterministic metrics** (clarity, relevance, empathy, etc.) — like a mini AI quality checker.

---

### ⚙️ Setup Steps

1. **Create environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

2. **Run migrations**
python manage.py migrate
python manage.py createsuperuser


3. **(Optional) Load sample data**
python manage.py loaddata fixtures/sample_chat.json


4. **Start server**
python manage.py runserver

