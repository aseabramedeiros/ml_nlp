# Notebook curation and execution report
All 24 original notebooks are retained. The 851 original code cells remain in each corresponding notebook (with targeted edits listed in the manifest). All 898 saved output objects and original execution counts were verified against the supplied notebooks; the additional project-location cells are unexecuted. No experiments were substituted by toy datasets.
## Original notebooks
| Notebook | Original code cells | Saved output objects | Modified source cells | Execution status |
|---|---:|---:|---:|---|
| [Email Spam Classification with SVM](../notebooks/text_classification/email_spam_svm.ipynb) | 16 | 10 | 0 | Historical outputs retained |
| [News Classification with TF-IDF and SVM](../notebooks/text_classification/fake_news_svm.ipynb) | 29 | 18 | 0 | Historical outputs retained |
| [Website Classification: Decision Tree and Random Forest](../notebooks/text_classification/website_classification_random_forest.ipynb) | 23 | 14 | 0 | Historical outputs retained |
| [Sentiment Analysis with Logistic Regression](../notebooks/sentiment_analysis/sentiment_logistic_regression.ipynb) | 31 | 21 | 0 | Historical outputs retained |
| [Sentiment Analysis with Support Vector Machines](../notebooks/sentiment_analysis/sentiment_svm.ipynb) | 27 | 18 | 0 | Historical outputs retained |
| [Sentiment Analysis with TF-IDF](../notebooks/sentiment_analysis/sentiment_tfidf.ipynb) | 32 | 79 | 2 | Historical outputs retained |
| [Sentiment Analysis with Word2Vec](../notebooks/sentiment_analysis/sentiment_word2vec.ipynb) | 52 | 33 | 1 | Historical outputs retained |
| [Neural Sentiment Analysis with Recurrent Networks](../notebooks/sentiment_analysis/sentiment_recurrent_network.ipynb) | 45 | 29 | 1 | Historical outputs retained |
| [Neural Sentiment Analysis with Pretrained GloVe](../notebooks/sentiment_analysis/sentiment_pretrained_glove.ipynb) | 49 | 27 | 3 | Historical outputs retained |
| [Neural Email Spam Classification](../notebooks/text_classification/email_spam_recurrent_network.ipynb) | 34 | 14 | 0 | Historical outputs retained |
| [Word-Level Binary Text Classification](../notebooks/deep_learning/word_level_binary_classification.ipynb) | 49 | 22 | 1 | Historical outputs retained |
| [Character-Level Multiclass Text Classification](../notebooks/deep_learning/character_level_multiclass_classification.ipynb) | 39 | 20 | 0 | Historical outputs retained |
| [GloVe Embeddings: Similarity and Analogies](../notebooks/deep_learning/glove_embeddings_analogies.ipynb) | 20 | 13 | 0 | Historical outputs retained |
| [German-to-English Seq2Seq Translation](../notebooks/deep_learning/seq2seq_language_translation.ipynb) | 28 | 6 | 0 | Historical outputs retained |
| [Applied NLP: Embeddings and Transformers](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb) | 34 | 30 | 2 | Historical outputs retained |
| [Natural Language Processing Foundations](../notebooks/nlp_foundations/nlp_foundations.ipynb) | 76 | 77 | 4 | Historical outputs retained |
| [Text Mining: Entities, Syntax and Topic Modeling](../notebooks/text_mining/text_mining.ipynb) | 91 | 62 | 1 | Historical outputs retained; historical error retained |
| [ABC News Headline Mining and Topic Modeling](../notebooks/text_mining/abc_news_topic_modeling.ipynb) | 21 | 14 | 0 | Historical outputs retained |
| [Medical Named Entity Recognition and Relationships](../notebooks/healthcare_nlp/medical_ner.ipynb) | 22 | 14 | 1 | Historical outputs retained |
| [Knowledge Graphs and LLMs for E-commerce Recommendations](../notebooks/knowledge_graphs/kg_llm_ecommerce_recommendations.ipynb) | 34 | 28 | 8 | Historical outputs retained |
| [Memotion Multimodal Sentiment Analysis](../notebooks/multimodal_learning/memotion_multimodal_analysis.ipynb) | 31 | 0 | 0 | No original output; rerun pending |
| [Multimodal Entailment with Keras](../notebooks/multimodal_learning/multimodal_entailment_keras.ipynb) | 21 | 14 | 0 | Historical outputs retained |
| [Shopee Multimodal Product Search](../notebooks/multimodal_learning/shopee_multimodal_search.ipynb) | 26 | 323 | 6 | Historical outputs retained |
| [Social Network Ads: Logistic Regression](../notebooks/applied_machine_learning/social_network_ads_logistic_regression.ipynb) | 21 | 12 | 0 | Historical outputs retained |

## New executions
The ABC News supplementary notebook ran 5 code cells and the KG structural verification ran 3. These are partial reproducibility checks with recorded outputs. Neither proves all original notebooks are executable.
## Code changes
The manifest lists modified original cell indices (zero-based in the original notebook). A project-location cell and study-specific Markdown documentation were added to each notebook. Changes address some hard-coded paths, deprecated API names, manual installation commands and credential handling. Original outputs intentionally remain unchanged, including historical errors (see manifest). The edited notebooks have not been executed end-to-end.
## Per-notebook caveats
- **Email Spam Classification with SVM:** Input appears to be a pre-engineered feature table, not necessarily raw email text. Review label and feature provenance before reuse.
- **News Classification with TF-IDF and SVM:** Text classification does not establish factual truth; source leakage and duplicate articles should be checked before generalizing scores.
- **Website Classification: Decision Tree and Random Forest:** Preserve both classifiers and historic metrics; rerun only with the original labeled dataset.
- **Sentiment Analysis with Logistic Regression:** Review labels are derived from rating thresholds in the source; these are historical results, not a new experiment.
- **Sentiment Analysis with Support Vector Machines:** Historical results are retained independently from the logistic-regression and TF-IDF studies.
- **Sentiment Analysis with TF-IDF:** The original feature inspections and plots are intentionally retained. Earlier vectorization/scaling decisions should be reviewed as part of a controlled rerun.
- **Sentiment Analysis with Word2Vec:** Historic code averages over the supplied sequence; inspect whether strings were tokenized before aggregation. Scaling train and test independently and old Gensim Word2Vec APIs require review before a controlled rerun. Historic outputs are not updated.
- **Neural Sentiment Analysis with Recurrent Networks:** Uses torchtext.legacy.data and older pandas APIs; use a compatible legacy environment or explicitly port and retest.
- **Neural Sentiment Analysis with Pretrained GloVe:** Uses historical TorchText Field and BucketIterator APIs and spaCy model alias. Stored output reflects the historical environment.
- **Neural Email Spam Classification:** Legacy TorchText API; no replacement with classical methods.
- **Word-Level Binary Text Classification:** Legacy tutorial-derived implementation; existing citations are retained.
- **Character-Level Multiclass Text Classification:** Preserves PyTorch tutorial attribution. Exact external names files are required.
- **GloVe Embeddings: Similarity and Analogies:** Pretrained weights require authorized download; results recorded historically.
- **German-to-English Seq2Seq Translation:** Tutorial-derived code and citations are retained. External parallel corpus is required.
- **Applied NLP: Embeddings and Transformers:** Original examples and output remain; named model availability and compatibility must be verified before downloading.
- **Natural Language Processing Foundations:** Portuguese text is retained because it is the subject of the analysis. Wikipedia and NLTK resources are external.
- **Text Mining: Entities, Syntax and Topic Modeling:** One historical output reports missing Ghostscript. That error is intentionally preserved and documented, not silently erased.
- **ABC News Headline Mining and Topic Modeling:** A supplementary notebook in validation/ reruns selected stages on the actual supplied corpus. The historical original remains separately visible.
- **Medical Named Entity Recognition and Relationships:** The graph pickle must be trusted before loading; the original assets are absent. Text associations do not constitute clinical evidence, treatment advice or clinical validation.
- **Knowledge Graphs and LLMs for E-commerce Recommendations:** No live LLM request was made during curation. Historical outputs are not new model responses. Configure compatible Java/Spark/GraphFrames and opt in to potentially billable calls.
- **Memotion Multimodal Sentiment Analysis:** The supplied notebook has no saved cell outputs; no data or TensorFlow here, so do not claim a run. Check split alignment and model compatibility when rerunning.
- **Multimodal Entailment with Keras:** External author attribution and URLs in the original cells are retained. No download or model execution was performed here.
- **Shopee Multimodal Product Search:** Preserves original model encoders and hundreds of rendered outputs. No pretrained weights, images or fresh inference were available.
- **Social Network Ads: Logistic Regression:** Historical data and outputs are not a current evaluation of real advertising outcomes.
