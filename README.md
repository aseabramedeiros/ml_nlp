# Machine Learning & Natural Language Processing

**Reproducible technical notebooks for text analytics, machine learning, knowledge graphs, and multimodal retrieval.**

This collection documents hands-on technical exploration of machine learning and NLP, organized around focused, runnable workflows. It complements research on data and knowledge engineering and decision support.

The notebooks are curated adaptations of earlier experiments, consolidated and modernized to run with a small CPU-only Python environment. They use self-contained illustrative data by default. Where underlying historical datasets, pretrained models, or external services were unavailable, the notebook uses an explicitly documented alternative; those demonstrations are not reproductions of historical experiments.

## Notebooks

| Area | Notebook | Techniques |
|---|---|---|
| NLP foundations | [Text representation](notebooks/nlp_foundations/text_representation.ipynb) | Tokenization, n-grams, bag of words, TF-IDF, cosine similarity |
| Text classification | [Spam detection](notebooks/text_classification/spam_detection.ipynb) | Logistic regression, linear SVM, random forest, evaluation |
| Text classification | [News text classification](notebooks/text_classification/news_classification.ipynb) | Supervised text classification and limitations of style-based signals |
| Sentiment analysis | [Comparative sentiment analysis](notebooks/sentiment_analysis/sentiment_classification.ipynb) | Sparse text features, classification baselines, macro F1 |
| Text mining | [Headline mining and topic modeling](notebooks/text_mining/topic_modeling.ipynb) | Temporal aggregation, term frequencies, LDA |
| Healthcare NLP | [Medical named entity recognition](notebooks/healthcare_nlp/medical_entity_recognition.ipynb) | Supervised token classification, BIO tags, exact-span assessment, textual co-occurrence |
| Knowledge engineering | [KG-grounded recommendations](notebooks/knowledge_graphs/kg_grounded_recommendations.ipynb) | Directed triples, graph-based evidence retrieval, transparent ranking, grounded prompt construction |
| Multimodal learning | [Multimodal product retrieval](notebooks/multimodal_learning/multimodal_product_retrieval.ipynb) | Text and visual feature fusion, cosine similarity, held-out queries |
| Applied ML | [Structured-data classification](notebooks/applied_machine_learning/structured_classification.ipynb) | Synthetic tabular data, logistic regression, random forest, ROC-AUC |

The healthcare notebook demonstrates entity extraction from fictional medical-domain text, not clinical decision-making. The knowledge graph notebook preserves the illustrative graph from the earlier e-commerce experiment; it does not invoke a hosted LLM.

## Getting started

Python 3.12 is the reference environment. A CPU is sufficient. No API keys or pretrained-model downloads are required in the default examples.

From the repository root:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux/macOS:

```bash
source .venv/bin/activate
```

Install the dependencies and run all code cells in isolated subprocesses:

```bash
python -m pip install -r requirements.txt
python tests/smoke_test.py
```

To use an interactive local notebook interface, install JupyterLab separately:

```bash
python -m pip install jupyterlab
jupyter lab
```

Open any notebook and run all cells in order. In Google Colab, open the notebook and install the required compatible packages if necessary; Colab's changing runtime was not tested for this release.

## Optional external datasets

Selected text-classification and headline-mining notebooks accept user-provided CSV files via environment variables. See [data inputs](docs/data_inputs.md). No third-party historical dataset, model weights, tokenizer pickle, or saved output artifact is included. User-provided data must have appropriate permission for the intended use.

## Reproducibility and validation

- Fixed random states and explicit train/test separation where relevant.
- No network calls, credentials or external services are required for default execution.
- Vectorizers and classifiers are fitted on training data or reference galleries only.
- Default examples were checked by running the Python code cells in order in separate subprocesses. See [validation](docs/validation.md).
- The historical experiments and their reported metrics are not reproduced by these lightweight demonstrations.

See [curation notes](docs/curation.md) for the consolidation decisions and the scope of the adaptations.
