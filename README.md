# Rishu Raja — Streamlit Portfolio

A modern dark-themed personal portfolio built with Streamlit.

## 1. Requirements
- Python 3.9 or newer
- pip

## 2. Setup

Open a terminal in this project folder and run:

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install packages:
```bash
pip install -r requirements.txt
```

Run:
```bash
streamlit run app.py
```

## 3. Add your profile photo and resume

Put your files in the `assets` folder:
- `assets/profile.jpg` — your profile photo (square or portrait works best)
- `assets/resume.pdf` — your latest resume (optional)

If no photo is present, the page shows an RR avatar.

## 4. Personalize before publishing

Open `app.py` and update the configuration near the top:
- `EMAIL`
- `LINKEDIN_URL`
- `GITHUB_URL`
- `LEETCODE_URL` (optional)

Review all project and experience descriptions so they accurately reflect your final work. Add GitHub project links if you want them displayed on project cards.

## 5. Deploy with Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py`, `requirements.txt`, `.streamlit`, and the `assets` folder (you do not need to upload `Change Image`, `__pycache__`, or `.ipynb_checkpoints`).
2. Visit https://share.streamlit.io/
3. Sign in with GitHub and select **New app**.
4. Choose your repository, branch, and `app.py`.
5. Deploy.

Keep personal contact details and resume information intentional before making the repository public.
