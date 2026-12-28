# Data Inputs

All notebooks run by default without external datasets. Examples are illustrative and not real-world benchmarks.

These notebooks support a user-supplied data file via an environment variable:

| Variable | Notebook | Expected columns |
|---|---|---|
| ML_NLP_SPAM_CSV | Spam detection | text, label |
| ML_NLP_NEWS_CSV | News text classification | text, label |
| ML_NLP_SENTIMENT_CSV | Sentiment classification | text, label |
| ML_NLP_HEADLINES_CSV | Headline mining | publish_date (YYYYMMDD), headline_text |

Example (PowerShell):

```powershell
$env:ML_NLP_SPAM_CSV = "C:\data\spam.csv"
jupyter lab
```

Supply UTF-8 CSV files with valid labels and enough examples of every class for a stratified holdout. If the historical data use different column names, map them explicitly before use. For example, a review dataset with text and numeric ratings requires a documented sentiment-label policy.

For headline mining, pandas can read a ZIP containing one CSV. The notebook samples up to 10,000 valid rows. Dates/counts describe the sampled data, not necessarily a complete archive.

External data paths are not used by the default smoke test. No third-party dataset redistribution rights have been established. Keep such data outside the public repository and obtain permission before publishing derivatives if needed.

The historical medical annotation corpus, model weights and CORD-19 subset, image datasets and neural embeddings are not supplied. The corresponding standalone notebooks do not claim to recreate those experiments.
