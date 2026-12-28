# Datasets and Pretrained Models

This page documents the data sources and external resources used by the ML/NLP notebooks. It records the expected local paths, dataset characteristics, relevant licenses and links to the associated experiments.

The notebooks retain their historical execution outputs. The references below support independent reproduction; they do not imply that every experiment has been rerun against the current releases of the datasets.

## 1. Obtaining the data

Download the required files from the indicated providers and place them at the paths specified below (relative to the repository root). Extract archives where necessary. The notebooks do not require a change to their original data-loading logic. Large datasets and model weights are normally obtained separately rather than committed to the repository.

For compatibility requirements, see the [execution guide](../docs/execution.md) and [data setup guide](../docs/data_setup.md).

**Provenance terminology**

- **Identified:** the source is explicitly cited in the notebook or the file, schema and historical outputs closely match a published dataset.
- **Related source:** the originating corpus or a matching distribution is available, but the exact historical version, local transformation, or original download location has not been established.
- **Unresolved:** the exact input or derived artifact has not been recovered.

Licenses are reported for the indicated distribution when verified. A missing license is not permission to redistribute. External datasets can change; record the release date and SHA-256 checksum of retrieved files before comparing new and historical results.

## 2. Text classification and sentiment analysis

### Amazon Fine Food Reviews

| Property | Value |
| --- | --- |
| Provenance | Identified; matching file name, first records, schema and dimensions |
| Local file | `datasets/Reviews.csv` |
| Historical dimensions | 568,454 rows × 10 columns |
| Fields | Id, ProductId, UserId, ProfileName, HelpfulnessNumerator, HelpfulnessDenominator, Score, Time, Summary, Text |
| Provider | Stanford Network Analysis Project (SNAP); CSV distribution on Kaggle |
| License | CC0, as stated on the Kaggle data card |

**Download:** [Kaggle — Amazon Fine Food Reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews). The [original SNAP collection](https://snap.stanford.edu/data/web-FineFoods.html) is also available in a different text format. Use the CSV distribution to match the notebook schema. The historical first product ID is `B001E4KFG0`.

**Reference:** McAuley, J., & Leskovec, J. (2013). From Amateurs to Connoisseurs: Modeling the Evolution of User Expertise through Online Reviews. WWW 2013.

**Notebooks:**
- [Sentiment Analysis — Logistic Regression](../notebooks/sentiment_analysis/sentiment_logistic_regression.ipynb)
- [Sentiment Analysis — Support Vector Machines](../notebooks/sentiment_analysis/sentiment_svm.ipynb)
- [Sentiment Analysis — TF-IDF](../notebooks/sentiment_analysis/sentiment_tfidf.ipynb)
- [Sentiment Analysis — Word2Vec](../notebooks/sentiment_analysis/sentiment_word2vec.ipynb) (also requires Google News vectors)

### Twitter Sentiment Analysis Training Corpus

| Property | Value |
| --- | --- |
| Provenance | Source cited explicitly; exact local CSV transformation unresolved |
| Local file | `datasets/tweets/tweets.csv` |
| Expected fields | ItemID, Sentiment, SentimentSource, SentimentText |
| Historical experiment | 50,000 records after selection, using sentiment and text; 40,000 training and 10,000 test records |
| License | Not verified for the historical CSV; observe source and platform terms |

**Source:** [Thinknook — Twitter Sentiment Analysis Training Corpus (2012)](https://thinknook.com/twitter-sentiment-analysis-training-corpus-dataset-2012-09-22/). A [related Hugging Face distribution](https://huggingface.co/datasets/carblacac/twitter-sentiment-analysis) documents the original archive, but has its own schema and splits.

The historical local file uses `pos` and `neg` labels and includes the Sentiment140 source identifier. The upstream corpus may use numeric labels and a different file name. Do not simply rename an arbitrary Sentiment140 export: match column names, ordering, label encoding and the original 50,000-record subset. The exact conversion used to create the local file is not recorded. The notebook creates its own `train_tweets.csv` and `test_tweets.csv`.

**Notebooks:**
- [Sentiment Analysis — Recurrent Neural Networks](../notebooks/sentiment_analysis/sentiment_recurrent_network.ipynb)
- [Sentiment Analysis — Pretrained GloVe](../notebooks/sentiment_analysis/sentiment_pretrained_glove.ipynb)

Both also use `glove.6B.100d`.

### Email Spam Classification Dataset CSV

| Property | Value |
| --- | --- |
| Provenance | Identified by matching file, dimensions and feature layout |
| Local file | `datasets/emails.csv` |
| Historical dimensions | 5,172 rows × 3,002 columns |
| Fields | Email No., 3,000 word-frequency features, Prediction |
| Provider | Balaka Biswas (Kaggle) |
| License | Verify the dataset card; not independently confirmed |

**Download:** [Kaggle — Email Spam Classification Dataset CSV](https://www.kaggle.com/datasets/balaka18/email-spam-classification-dataset-csv).

This is a numeric word-frequency matrix, not a raw email-text corpus. The historical first identifier is `Email 1`. The target uses 1 for spam and 0 for non-spam.

**Notebook:** [Email Spam Classification with SVM](../notebooks/text_classification/email_spam_svm.ipynb).

### SMS Spam Collection

| Property | Value |
| --- | --- |
| Provenance | Explicitly cited CSV distribution and matching columns |
| Local file | `datasets/ham-spam/spam.csv` |
| Expected fields | v1 (ham/spam), v2 (message); the CSV may include extra empty columns |
| Historical experiment | 5,572 records in the RNN train/test split |
| License | UCI source: CC BY 4.0; verify the Kaggle distribution terms separately |

**Download:** [Kaggle — SMS Spam Collection Dataset](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset). The [UCI source](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) distributes a text file and reports 5,574 messages; its layout is not identical to the historical CSV. The notebooks read the Kaggle-style CSV with Latin-1 encoding.

**Reference:** Almeida, T., & Hidalgo, J. (2011). SMS Spam Collection [Dataset]. UCI Machine Learning Repository. [DOI: 10.24432/C5CC84](https://doi.org/10.24432/C5CC84).

**Notebooks:**
- [Email Spam Classification with a Recurrent Network](../notebooks/text_classification/email_spam_recurrent_network.ipynb)
- [Word-level Binary Text Classification](../notebooks/deep_learning/word_level_binary_classification.ipynb)

These experiments classify SMS messages, despite the email-spam wording of one notebook.

### ISOT Fake and Real News

| Property | Value |
| --- | --- |
| Provenance | Identified by matching file names, article samples and combined size |
| Local files | `datasets/Fake.csv`, `datasets/True.csv` |
| Historical dimensions | 44,898 combined rows before cleaning; four source fields plus the notebook-generated class label |
| Fields | title, text, subject, date |
| Provider | ISOT Research Lab, University of Victoria; Kaggle distribution |
| License | Review ISOT and Kaggle conditions and the rights of the underlying news articles |

**Download:** [Kaggle — Fake and Real News Dataset](https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset). See the [ISOT research lab dataset page](https://onlineacademiccommunity.uvic.ca/isot/2022/11/27/fake-news-detection-datasets/) for primary-source information and citations.

**Notebook:** [News Classification with TF-IDF and SVM](../notebooks/text_classification/fake_news_svm.ipynb).

The source labels define this benchmark; classifier scores should not be interpreted as evidence of general-purpose factual verification.

### Website Classification

| Property | Value |
| --- | --- |
| Provenance | Probable matching distribution; historical dimensions and schema corroborated, exact download not verified |
| Local file | `datasets/website_classification.csv` |
| Historical dimensions | 1,408 rows × 4 columns |
| Fields | Unnamed: 0, website_url, cleaned_website_text, Category |
| License | Not verified; check the dataset card and the rights of the source websites |

**Candidate download:** [Kaggle — Website Classification (Hetul Mehta)](https://www.kaggle.com/datasets/hetulmehta/website-classification). An [independent description of the dataset](https://ghoshratul063.medium.com/website-classification-prediction-using-naive-bayes-classifier-e8fa956c8f13) records the same dimensions and field names.

The original notebook starts with travel websites, including Booking.com and Expedia. Verify that the downloaded file has the expected schema and ordering.

**Notebook:** [Website Classification — Decision Tree and Random Forest](../notebooks/text_classification/website_classification_random_forest.ipynb).

### Social Network Ads

| Property | Value |
| --- | --- |
| Provenance | Matching distribution identified; original publisher and historical license unresolved |
| Local file | `datasets/Social_Network_Ads.csv` |
| Historical dimensions | 400 rows × 5 columns |
| Fields | User ID, Gender, Age, EstimatedSalary, Purchased |
| License | Not verified |

**Matching distribution:** [Hugging Face — Social_Network_Ads.csv](https://huggingface.co/datasets/Rodrigopiva/Social_Network_Ads.csv/blob/main/Social_Network_Ads.csv). Its initial records and dimensions match the historical notebook (first User ID: 15624510).

**Notebook:** [Social Network Ads — Logistic Regression](../notebooks/applied_machine_learning/social_network_ads_logistic_regression.ipynb).

## 3. Text mining, language resources and healthcare NLP

### A Million News Headlines (ABC News)

| Property | Value |
| --- | --- |
| Provenance | Identified; historical archive retained in this repository |
| Local archive | `datasets/abcnews-date-text.csv.zip` |
| Local CSV | `datasets/abcnews-date-text.csv` |
| Historical corpus | 1,103,663 headlines, 2003-02-19 through 2017-12-31 |
| Fields | publish_date, headline_text |
| Publisher | Rohit Kulkarni, based on Australian Broadcasting Corporation headlines |
| License | CC0 as stated by the Kaggle distribution |

**Source:** [Kaggle — A Million News Headlines](https://www.kaggle.com/datasets/therohk/million-headlines). The current edition spans a longer period than the historical archive. Use the bundled ZIP for the historical experiment rather than replacing it with the latest version.

Extract the ZIP into `datasets/` for the original notebook. The validation notebook reads the archive directly.

**Reference:** Kulkarni, R. (2017). A Million News Headlines [Dataset]. [DOI: 10.7910/DVN/SYBGZL](https://doi.org/10.7910/DVN/SYBGZL).

**Notebooks:**
- [ABC News Topic Modeling](../notebooks/text_mining/abc_news_topic_modeling.ipynb)
- [ABC News — supplementary validation](../validation/abc_news_reexecution.ipynb)

### CORD-19: COVID-19 Open Research Dataset

| Property | Value |
| --- | --- |
| Provenance | Corpus identified; exact historical release unresolved |
| Local directory | `datasets/Medical/CORD-19-research-challenge/` |
| Expected layout | `document_parses/pdf_json/` and relevant article JSON files |
| Historical experiment | Up to 300 JSON files collected before shuffling |
| Provider | Allen Institute for AI (AI2) and collaborators |
| License | CORD-19 dataset agreement and article-specific rights |

**Download and documentation:** [Kaggle — CORD-19 Research Challenge](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge); [AI2 — CORD-19 repository](https://github.com/allenai/cord19); [dataset license](https://github.com/allenai/cord19/blob/master/LICENSE).

**Reference:** Wang, L. L., et al. (2020). CORD-19: The COVID-19 Open Research Dataset. [arXiv:2004.10706](https://arxiv.org/abs/2004.10706).

The notebook enumerates local JSON files before shuffling the sample. The exact CORD-19 snapshot and selection are not established; using a newer release or a different directory enumeration can change the output.

**Notebook:** [Medical Named Entity Recognition](../notebooks/healthcare_nlp/medical_ner.ipynb).

#### Additional medical research artifacts

The following resources are distinct from the public CORD-19 corpus and should not be assumed to be part of its standard download.

| Expected local artifact | Role and availability |
| --- | --- |
| `datasets/Medical/Corona2.json` | Annotation corpus containing examples, content and entity annotations with character offsets. Exact source and license unresolved. Required for both the Medical NER training and the medical topic-modeling example. |
| `datasets/Medical/` (spaCy model files) | Custom NER model trained by the notebook; generated by the training cells if the annotation corpus and compatible environment are available. Historical checkpoint not recovered. |
| `datasets/Medical/CORD-19-research-challenge/graph.pkl` | Serialized graph used by the historical notebook; exact artifact not recovered. Do not deserialize an untrusted pickle. |

**Notebooks:** [Medical NER](../notebooks/healthcare_nlp/medical_ner.ipynb) and [Text Mining](../notebooks/text_mining/text_mining.ipynb).

Public availability of CORD-19 does not establish availability of the annotation corpus, trained model or serialized graph.

### Language resources

| Resource | Source and usage |
| --- | --- |
| Wikipedia (Portuguese) | [Processamento de linguagem natural](https://pt.wikipedia.org/wiki/Processamento_de_linguagem_natural), retrieved by the notebook via Wikipedia API. The page revision was not pinned; content may differ. Observe the page's attribution and licensing terms. |
| NLTK corpora | [NLTK Data](https://www.nltk.org/nltk_data/) and [installation instructions](https://www.nltk.org/data.html). Resources referenced include Brown, Treebank, Movie Reviews, Reuters, Names, Mac-Morpho, Floresta, Stopwords, Punkt, RSLP and POS tagger data. Each corpus has its own provenance and license. |
| spaCy | [Official trained pipelines](https://spacy.io/models): `en_core_web_sm` and `pt_core_news_sm`. Earlier experiments also use the legacy `en` model alias. Choose a version compatible with the notebook; model-specific licenses apply. |
| TextBlob | [TextBlob documentation](https://textblob.readthedocs.io/) and its POS-tagging resources for the ABC News experiment. |

**Notebooks:** [NLP Foundations](../notebooks/nlp_foundations/nlp_foundations.ipynb), [Text Mining](../notebooks/text_mining/text_mining.ipynb), [Applied NLP](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb), [ABC News](../notebooks/text_mining/abc_news_topic_modeling.ipynb), [Medical NER](../notebooks/healthcare_nlp/medical_ner.ipynb), and the sentiment/spam studies where indicated in their code.

## 4. Deep learning datasets

### Character-level name classification

- **Source:** [PyTorch character-level RNN tutorial](https://pytorch.org/tutorials/intermediate/char_rnn_classification_tutorial.html); [tutorial data archive](https://download.pytorch.org/tutorial/data.zip).
- **Local layout:** `datasets/data/names/*.txt` (18 language-named text files, one name per line).
- **Provenance:** tutorial explicitly cited; exact historical archive checksum unavailable.
- **License:** consult the tutorial dataset's terms; the code license does not establish the data license.

Extract the archive so the `data/names` directory is under `datasets/`.

**Notebook:** [Character-level Multiclass Classification](../notebooks/deep_learning/character_level_multiclass_classification.ipynb).

### German–English bilingual sentence pairs

- **Source:** [ManyThings bilingual sentence pairs](https://www.manythings.org/anki/) from the Tatoeba project; [PyTorch sequence-to-sequence tutorial](https://pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html).
- **Local file:** `datasets/data/eng-deu.txt` (the code requests `eng-deu.txt`; the upstream German archive may use `deu.txt`).
- **Historical dimensions:** 176,692 sentence pairs before filtering; 9,678 after filtering.
- **Provenance:** explicit source, historical snapshot not confirmed.
- **License:** inspect sentence-level attribution and licenses supplied with the Tatoeba download.

The notebook expects a two-column tab-separated file (English, German). Current releases may add an attribution column and have different counts: retain the attribution separately and prepare a compatible local two-column copy without changing the historical notebook.

**Notebook:** [Sequence-to-sequence Language Translation](../notebooks/deep_learning/seq2seq_language_translation.ipynb).

## 5. Multimodal datasets

### Shopee — Price Match Guarantee

- **Source:** [Kaggle competition data](https://www.kaggle.com/competitions/shopee-product-matching/data).
- **Local layout:** `datasets/shopee-product-matching/train.csv` and `datasets/shopee-product-matching/train_images/`; the notebook also provides the `ML_NLP_SHOPEE_DIR` environment setting for the dataset root. Check any remaining historical image paths in the notebook.
- **Expected fields:** posting_id, image, image_phash, title, label_group.
- **Historical data:** the saved training split contains 20,550 rows and four input columns, consistent with a 60% split of the 34,250-post training data.
- **Provenance:** named competition and matching schema.
- **License/access:** subject to Kaggle competition rules; account and acceptance may be required.

**Notebook:** [Shopee Multimodal Search](../notebooks/multimodal_learning/shopee_multimodal_search.ipynb). Uses Sentence Transformers and ImageNet-pretrained MobileNet.

### Memotion Analysis (SemEval-2020, Task 8)

- **Source:** [SemEval-2020 Memotion Analysis — Zenodo](https://zenodo.org/records/3960165); [Kaggle dataset associated with William Scott](https://www.kaggle.com/datasets/williamscott701/memotion-dataset-7k).
- **Local layout:** `datasets/memotion_dataset_7k/labels_img.csv` and `datasets/memotion_dataset_7k/images/`.
- **Expected fields:** image_name, text_ocr, humour, sarcasm, offensive, motivational, overall_sentiment, and the other text fields specified in the notebook.
- **Provenance:** originating corpus identified; the exact local `labels_img.csv` variant has not been recovered (standard distributions may use `labels.csv`).
- **License:** inspect benchmark terms and rights attached to individual memes/images.

**Reference:** Sharma, C., et al. (2020). SemEval-2020 Task 8: Memotion Analysis — The Visuo-Lingual Metaphor! SemEval 2020.

**Notebook:** [Memotion Multimodal Analysis](../notebooks/multimodal_learning/memotion_multimodal_analysis.ipynb). Uses ImageNet-pretrained ResNet50 and VGG16. Exact label file compatibility remains unverified.

### Recognizing Multimodal Entailment

- **Original source:** [Google Research dataset](https://github.com/google-research-datasets/recognizing-multimodal-entailment).
- **Distribution used in the notebook:** [Multimodal Entailment Baseline](https://github.com/sayakpaul/Multimodal-Entailment-Baseline).
- **Inputs:** [tweets.csv](https://github.com/sayakpaul/Multimodal-Entailment-Baseline/raw/main/csvs/tweets.csv) and [tweet_images.tar.gz](https://github.com/sayakpaul/Multimodal-Entailment-Baseline/releases/download/v1.0.0/tweet_images.tar.gz).
- **Provenance:** exact URLs cited in the notebook.
- **Access/license:** review Google Research's dataset terms and the rights and platform conditions for social-media content.

The historical notebook already retrieves data from these URLs; a separate local CSV is not required under that workflow. This dataset is different from the Twitter sentiment corpus.

**Notebook:** [Multimodal Entailment with Keras](../notebooks/multimodal_learning/multimodal_entailment_keras.ipynb).

## 6. Pretrained embeddings and models

Obtain the specific versions below rather than substituting a model of the same architecture. Model revisions and historical dependency versions were not always recorded; refer to provider model cards for licenses and access requirements.

### Word embeddings

| Model / file | Source and expected location | Applicable notebooks |
| --- | --- | --- |
| Google News Word2Vec, 300d: `GoogleNews-vectors-negative300.bin` | [Original Word2Vec project archive](https://code.google.com/archive/p/word2vec/); [documented mirror](https://github.com/mmihaltz/word2vec-GoogleNews-vectors). Extract the binary; default `datasets/GoogleNews-vectors-negative300.bin` or set `ML_NLP_GOOGLE_NEWS_VECTORS`. Verify weight-specific terms. | [Word2Vec sentiment](../notebooks/sentiment_analysis/sentiment_word2vec.ipynb), [Applied NLP](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb) |
| GloVe 6B, 100d: `glove.6B.100d.txt` | [Stanford GloVe](https://nlp.stanford.edu/projects/glove/), `glove.6B.zip`. Legacy TorchText obtains/caches these vectors. PDDL 1.0. | [GloVe analogies](../notebooks/deep_learning/glove_embeddings_analogies.ipynb), [RNN sentiment](../notebooks/sentiment_analysis/sentiment_recurrent_network.ipynb), [Pretrained GloVe sentiment](../notebooks/sentiment_analysis/sentiment_pretrained_glove.ipynb) |
| GloVe Twitter 27B, 25d: `glove.twitter.27B.25d.txt` | [Stanford GloVe](https://nlp.stanford.edu/projects/glove/), `glove.twitter.27B.zip`. Historical path: `C:\Temp\glove.twitter.27B.25d.txt`; resolve the file according to the notebook. PDDL 1.0. | [Applied NLP](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb) |
| fastText English, 300d: `wiki-news-300d-1M.vec` | [Official fastText English vectors](https://fasttext.cc/docs/en/english-vectors.html), `wiki-news-300d-1M.vec.zip` (not the subword edition). Default `datasets/wiki-news-300d-1M.vec` or set `ML_NLP_FASTTEXT_VECTORS`. CC BY-SA 3.0. | [Applied NLP](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb) |

### Transformer checkpoints

The [Applied NLP notebook](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb) requests the following Hugging Face identifiers. Use the exact model cards for checkpoint downloads, terms and required citations.

| Checkpoint | Task |
| --- | --- |
| [csarron/roberta-base-squad-v1](https://huggingface.co/csarron/roberta-base-squad-v1) | Extractive question answering |
| [sshleifer/distilbart-cnn-12-6](https://huggingface.co/sshleifer/distilbart-cnn-12-6) | Summarization |
| [t5-base](https://huggingface.co/google-t5/t5-base) | English–French translation |
| [unicamp-dl/translation-en-pt-t5](https://huggingface.co/unicamp-dl/translation-en-pt-t5) | English–Portuguese translation |
| [gpt2](https://huggingface.co/openai-community/gpt2) | Text generation |
| [nlptown/bert-base-multilingual-uncased-sentiment](https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment) | Multilingual review sentiment classification |

### Multimodal pretrained models

| Model | Source | Notebook |
| --- | --- | --- |
| `stsb-distilbert-base` | [Sentence Transformers checkpoint](https://huggingface.co/sentence-transformers/stsb-distilbert-base) | [Shopee Multimodal Search](../notebooks/multimodal_learning/shopee_multimodal_search.ipynb) |
| MobileNet (ImageNet) | [Keras applications](https://keras.io/api/applications/mobilenet/) | [Shopee](../notebooks/multimodal_learning/shopee_multimodal_search.ipynb) |
| ResNet50 and VGG16 (ImageNet) | [Keras applications](https://keras.io/api/applications/) | [Memotion](../notebooks/multimodal_learning/memotion_multimodal_analysis.ipynb) |
| Small BERT | [TensorFlow Hub — bert_en_uncased_L-2_H-256_A-4/1](https://tfhub.dev/tensorflow/small_bert/bert_en_uncased_L-2_H-256_A-4/1) | [Multimodal Entailment](../notebooks/multimodal_learning/multimodal_entailment_keras.ipynb) |
| BERT preprocessor | [TensorFlow Hub — bert_en_uncased_preprocess/3](https://tfhub.dev/tensorflow/bert_en_uncased_preprocess/3) | [Multimodal Entailment](../notebooks/multimodal_learning/multimodal_entailment_keras.ipynb) |
| ResNet50V2 (ImageNet) | [Keras applications](https://keras.io/api/applications/resnet/) | [Multimodal Entailment](../notebooks/multimodal_learning/multimodal_entailment_keras.ipynb) |

The TensorFlow Hub URLs are the handles in the notebook; provider redirections or compatible historical packages may be needed. Consult the weight-specific terms.

## 7. Embedded and derived artifacts

- [Knowledge Graphs and LLMs for E-commerce Recommendations](../notebooks/knowledge_graphs/kg_llm_ecommerce_recommendations.ipynb): the illustrative graph is defined in the notebook (42 vertices and 69 edges). No external dataset is needed for the graph itself. Full execution requires compatible Spark/GraphFrames components and authorized access to the historical `gpt-4` API model. Never commit API credentials. See the [graph verification notebook](../validation/kg_graph_verification.ipynb).
- `datasets/tokenizer`: serialized tokenizer retained from the historical project. Its exact training provenance is not documented; only load trusted serialized artifacts.
- Generated train/test splits, graphs, learned models, image/text embeddings and other derived files are outputs of individual notebooks, not interchangeable with their upstream datasets.

## 8. Reproduction checklist

1. Follow the source links and record the exact downloaded version, license and checksum.
2. Place files at the expected local paths, checking the format and dimensions against the historical observations above.
3. Review the [execution guide](../docs/execution.md) for library compatibility and run the notebook from a separate working copy if comparing historical outputs.
4. If an exact edition or custom annotation file cannot be recovered, report the difference explicitly rather than treating another dataset as identical.
5. Keep original historical outputs separate from new results. Do not redistribute raw text, images, identifiers, model weights or other artifacts unless the applicable terms permit it.
