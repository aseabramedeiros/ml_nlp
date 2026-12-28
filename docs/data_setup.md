# Data and model setup

Place the exact original datasets and model weights in the indicated locations. Do not replace them with similarly named or synthesized data if comparing historical metrics. The source notebooks specify schemas and, where available, original citations.

## Bundled inputs

The archive `datasets/abcnews-date-text.csv.zip` is the original file supplied with this project. The supplementary notebook reads it directly. To run the historical ABC News notebook, extract the CSV into `datasets/`. For example, in PowerShell from the repository root:

```powershell
Expand-Archive -Path datasets/abcnews-date-text.csv.zip -DestinationPath datasets
```

The supplied tokenizer and generated graph/image artifacts are retained without executing or deserializing them. Only load serialized files you trust. Check data-source permissions before publishing.

## Notebook-specific inputs

### [Email Spam Classification with SVM](../notebooks/text_classification/email_spam_svm.ipynb)

- Inputs: datasets/emails.csv (feature matrix and target as expected by original cells)
- Dependencies: pandas, numpy, matplotlib, Pillow, scikit-learn

### [News Classification with TF-IDF and SVM](../notebooks/text_classification/fake_news_svm.ipynb)

- Inputs: datasets/Fake.csv and datasets/True.csv
- Dependencies: pandas, numpy, matplotlib, Pillow, scikit-learn

### [Website Classification: Decision Tree and Random Forest](../notebooks/text_classification/website_classification_random_forest.ipynb)

- Inputs: datasets/website_classification.csv
- Dependencies: pandas, numpy, matplotlib, seaborn, wordcloud, scikit-learn

### [Sentiment Analysis with Logistic Regression](../notebooks/sentiment_analysis/sentiment_logistic_regression.ipynb)

- Inputs: datasets/Reviews.csv (Text, Score; original dataset not included)
- Dependencies: pandas, numpy, matplotlib, Pillow, nltk, wordcloud, scikit-learn; NLTK stopwords corpus

### [Sentiment Analysis with Support Vector Machines](../notebooks/sentiment_analysis/sentiment_svm.ipynb)

- Inputs: datasets/Reviews.csv (Text, Score)
- Dependencies: pandas, numpy, matplotlib, Pillow, nltk, wordcloud, scikit-learn; NLTK stopwords corpus

### [Sentiment Analysis with TF-IDF](../notebooks/sentiment_analysis/sentiment_tfidf.ipynb)

- Inputs: datasets/Reviews.csv (Text, Score)
- Dependencies: nltk, texthero, pandas, numpy, matplotlib, Pillow, wordcloud, scikit-learn; NLTK stopwords corpus

### [Sentiment Analysis with Word2Vec](../notebooks/sentiment_analysis/sentiment_word2vec.ipynb)

- Inputs: datasets/Reviews.csv; GoogleNews-vectors-negative300.bin (set ML_NLP_GOOGLE_NEWS_VECTORS)
- Dependencies: nltk, texthero, pandas, numpy, matplotlib, Pillow, gensim, wordcloud, scikit-learn; NLTK stopwords corpus

### [Neural Sentiment Analysis with Recurrent Networks](../notebooks/sentiment_analysis/sentiment_recurrent_network.ipynb)

- Inputs: datasets/tweets/tweets.csv (Sentiment, SentimentText); pretrained vectors downloaded by TorchText
- Dependencies: PyTorch, legacy TorchText, spaCy (en_core_web_sm), pandas, seaborn, matplotlib, scikit-learn

### [Neural Sentiment Analysis with Pretrained GloVe](../notebooks/sentiment_analysis/sentiment_pretrained_glove.ipynb)

- Inputs: datasets/tweets/tweets.csv; GloVe vectors; original source referenced in notebook
- Dependencies: PyTorch, legacy TorchText, spaCy English model, pandas, seaborn, matplotlib, scikit-learn

### [Neural Email Spam Classification](../notebooks/text_classification/email_spam_recurrent_network.ipynb)

- Inputs: datasets/ham-spam/spam.csv (Latin-1); original SMS spam dataset
- Dependencies: pandas, numpy, scikit-learn, PyTorch, legacy TorchText, nltk (punkt)

### [Word-Level Binary Text Classification](../notebooks/deep_learning/word_level_binary_classification.ipynb)

- Inputs: datasets/ham-spam/spam.csv; source citation retained in original documentation
- Dependencies: pandas, numpy, scikit-learn, PyTorch, legacy TorchText, nltk (punkt)

### [Character-Level Multiclass Text Classification](../notebooks/deep_learning/character_level_multiclass_classification.ipynb)

- Inputs: datasets/names/*.txt or the exact names directory specified by the original glob
- Dependencies: PyTorch, matplotlib

### [GloVe Embeddings: Similarity and Analogies](../notebooks/deep_learning/glove_embeddings_analogies.ipynb)

- Inputs: Pretrained GloVe weights requested by torchtext.vocab (see original cell)
- Dependencies: PyTorch and compatible TorchText

### [German-to-English Seq2Seq Translation](../notebooks/deep_learning/seq2seq_language_translation.ipynb)

- Inputs: datasets/data/deu-eng.txt or exact language pair expected by prepareData; original source cited
- Dependencies: PyTorch, numpy, matplotlib

### [Applied NLP: Embeddings and Transformers](../notebooks/nlp_foundations/applied_nlp_transformers.ipynb)

- Inputs: GoogleNews-vectors-negative300.bin; wiki-news-300d-1M.vec; GloVe model and named Hugging Face checkpoints
- Dependencies: transformers, torch, tensorflow, nltk, spaCy, gensim, pandas, numpy, matplotlib, Pillow

### [Natural Language Processing Foundations](../notebooks/nlp_foundations/nlp_foundations.ipynb)

- Inputs: Portuguese Wikipedia page / text and original NLTK corpora; see source notebook
- Dependencies: unidecode, wikipedia, wikipedia-api, nltk, spaCy Portuguese model, texthero, pandas, matplotlib, scikit-learn

### [Text Mining: Entities, Syntax and Topic Modeling](../notebooks/text_mining/text_mining.ipynb)

- Inputs: NLTK corpora, spaCy English/Portuguese models, datasets/Medical/Corona2.json and referenced text resources
- Dependencies: nltk, spaCy, gensim, scikit-learn, pandas, numpy, matplotlib, unidecode, texthero, Pillow; Ghostscript/Tk for legacy tree rendering

### [ABC News Headline Mining and Topic Modeling](../notebooks/text_mining/abc_news_topic_modeling.ipynb)

- Inputs: datasets/abcnews-date-text.csv (or extract the original single-file ZIP)
- Dependencies: pandas, numpy, scipy, matplotlib, NLTK, textblob, gensim, spaCy, unidecode, scikit-learn

### [Medical Named Entity Recognition and Relationships](../notebooks/healthcare_nlp/medical_ner.ipynb)

- Inputs: datasets/Medical/Corona2.json; datasets/Medical/CORD-19-research-challenge/ (JSON documents and trusted graph.pkl); trained spaCy model directory
- Dependencies: legacy spaCy API, nltk, texthero, pandas, numpy, networkx, matplotlib, plotly, ipywidgets, Pillow

### [Knowledge Graphs and LLMs for E-commerce Recommendations](../notebooks/knowledge_graphs/kg_llm_ecommerce_recommendations.ipynb)

- Inputs: Embedded illustrative graph; compatible Spark/GraphFrames JAR; authorized OpenAI credentials only for explicit LLM calls
- Dependencies: pyspark, graphframes, plotly, igraph, openai, Java/Spark compatible with GraphFrames JAR

### [Memotion Multimodal Sentiment Analysis](../notebooks/multimodal_learning/memotion_multimodal_analysis.ipynb)

- Inputs: datasets/memotion_dataset_7k/labels_img.csv and corresponding image directory; pretrained ResNet50 weights
- Dependencies: TensorFlow/Keras, numpy, pandas, scikit-learn, matplotlib, Pillow, tqdm

### [Multimodal Entailment with Keras](../notebooks/multimodal_learning/multimodal_entailment_keras.ipynb)

- Inputs: External Multimodal Entailment Baseline dataset and TensorFlow Hub BERT weights specified by original code
- Dependencies: TensorFlow, tensorflow-hub, tensorflow-text, pandas, numpy, scikit-learn, matplotlib, graphviz

### [Shopee Multimodal Product Search](../notebooks/multimodal_learning/shopee_multimodal_search.ipynb)

- Inputs: train.csv and train_images/ from the Shopee product-matching corpus; configure ML_NLP_SHOPEE_DIR
- Dependencies: numpy, pandas, TensorFlow, Pillow, matplotlib, scikit-learn, sentence-transformers; compatible pretrained weights and GPU for original workflow

### [Social Network Ads: Logistic Regression](../notebooks/applied_machine_learning/social_network_ads_logistic_regression.ipynb)

- Inputs: datasets/Social_Network_Ads.csv
- Dependencies: pandas, scikit-learn
