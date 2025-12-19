# Purchase-Intent NLP on YouTube Trending Comments

## 🎯 Project Overview

Detect purchase-intent–related language in YouTube comments and analyze how intent signals relate to video engagement outcomes (views/likes/comment_total + ratios).

**Dataset:** USvideos.csv, UScomments.csv (YouTube Trending Data)

## 📊 Label Schema (Final: 5 Classes)

| Label | Meaning | Examples |
|-------|---------|----------|
| BUY_INTENT | Explicit purchase or acquisition | "I bought this", "Where can I buy?", "Link?" |
| COMPARISON | Comparing alternatives | "Better than X?", "vs Samsung?" |
| SKEPTICISM | Doubt / distrust | "Scam?", "Does it actually work?" |
| HYPE_SOCIAL | Excitement / social proof | "🔥🔥", "W", "Everyone buying", "Trending!!!" |
| OTHER | Everything else (general reactions, jokes, off-topic) | "Nice video", "First!" |

> Note: In our annotation stage we initially included `PRICE_INQUIRY`, then merged it into `BUY_INTENT` to improve class robustness.

## 📁 Project Structure

\`\`\`
yt-intent-nlp/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/                    # Original data files
│   ├── interim/                # Cleaned intermediate data
│   └── processed/              # Final processed data
├── notebooks/
│   ├── 01_load_and_sanity.ipynb
│   ├── 02_text_clean_and_sample.ipynb
│   ├── 03_label_goldset.ipynb
│   ├── 04_tfidf_baseline.ipynb
│   ├── 05_minilm_models.ipynb
│   └── 06_analysis_figures.ipynb
├── src/
│   ├── config.py
│   ├── data/
│   ├── nlp/
│   └── analysis/
├── outputs/
│   ├── models/
│   └── tables/
└── reports/
    └── figures/
\`\`\`

## 🔧 Setup

\`\`\`bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
\`\`\`

## 📓 Notebook Execution Order

1. **01_load_and_sanity.ipynb** - Load CSVs, validate joins, save clean interim data
2. **02_text_clean_and_sample.ipynb** - Clean text + create balanced labeling pool
3. **03_label_goldset.ipynb** - Create gold labeled dataset (800-1500 samples)
4. **04_tfidf_baseline.ipynb** - TF-IDF + Logistic Regression baseline
5. **05_MiniLM_Models.ipynb** - MiniLM embedding + semantic upgrade
6. **06_analysis_figures.ipynb** - Connect intent signals → engagement outcomes
7. **07_ensemble_ablation.ipynb** - Feature stacking + ablation (class balancing)

## 🧾 Data Note

Raw dataset files and large intermediate artifacts are not tracked in git by default. Run the notebooks (01→07) to regenerate `data/`, `outputs/`, and `reports/figures/`.

## 👥 Team

- Yunshuo Tian

## 📅 Course

CISC6210 - Natural Language Processing (Fall 2025)
