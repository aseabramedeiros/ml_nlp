# Machine Learning and Natural Language Processing

A collection of practical experiments in machine learning, NLP, text mining, deep learning, multimodal learning and knowledge-based recommendation. The notebooks explore distinct problems, datasets, representations and evaluation techniques.

## Explore the notebooks

The original experiments and their saved cell outputs are retained. Open a notebook on GitHub to inspect available tables, plots, predictions and training logs without running code. Some interactive widgets or very large outputs may require opening the notebook locally.

### Sentiment Analysis

- [Sentiment Analysis with Logistic Regression](notebooks/sentiment_analysis/sentiment_logistic_regression.ipynb) — Original review-based sentiment analysis, including rating distribution, word clouds, count-vector features, logistic regression, confusion analysis and metrics.
- [Sentiment Analysis with Support Vector Machines](notebooks/sentiment_analysis/sentiment_svm.ipynb) — Original review analysis with rating distributions, word clouds, count-vector representations, linear SVM, confusion analysis and classification metrics.
- [Sentiment Analysis with TF-IDF](notebooks/sentiment_analysis/sentiment_tfidf.ipynb) — Original review preprocessing, word clouds, rating-based sentiment labels, sparse TF-IDF analysis, linear SVM and classification metrics.
- [Sentiment Analysis with Word2Vec](notebooks/sentiment_analysis/sentiment_word2vec.ipynb) — Original pretrained Google News embedding exploration, word similarity/analogy, review analysis, embedding aggregation, SVM/SGD classification, training an in-domain Word2Vec model, and evaluation.
- [Neural Sentiment Analysis with Recurrent Networks](notebooks/sentiment_analysis/sentiment_recurrent_network.ipynb) — Original tweet preprocessing, vocabulary construction, pretrained embeddings, bidirectional recurrent architecture, training loop and inference.
- [Neural Sentiment Analysis with Pretrained GloVe](notebooks/sentiment_analysis/sentiment_pretrained_glove.ipynb) — Original tweet corpus, preprocessing, pretrained GloVe vocabulary, embedding initialization, recurrent network training and sentiment inference.

### Text Classification

- [Email Spam Classification with SVM](notebooks/text_classification/email_spam_svm.ipynb) — Email feature classification using a linear SVM; inspection of dataset, train/test split, predictions, confusion matrix and classification metrics.
- [News Classification with TF-IDF and SVM](notebooks/text_classification/fake_news_svm.ipynb) — Original fake/true dataset ingestion, text cleaning, TF-IDF, linear SVM and evaluation.
- [Website Classification: Decision Tree and Random Forest](notebooks/text_classification/website_classification_random_forest.ipynb) — Original website text dataset, word-cloud analysis, count vectors, decision tree and random forest classifiers.
- [Neural Email Spam Classification](notebooks/text_classification/email_spam_recurrent_network.ipynb) — Original ham/spam corpus, recurrent neural text classifier, data split, vocabulary, training and prediction.

### NLP Foundations

- [Applied NLP: Embeddings and Transformers](notebooks/nlp_foundations/applied_nlp_transformers.ipynb) — Original Word2Vec/GloVe/FastText exploration plus transformer question answering, summarization, translation, text generation and classification.
- [Natural Language Processing Foundations](notebooks/nlp_foundations/nlp_foundations.ipynb) — Original tokenization, normalization, regular expressions, stopword removal, stemming, lemmatization, n-grams, bag of words and TF-IDF, including Portuguese-language text.

### Text Mining and Topic Modeling

- [Text Mining: Entities, Syntax and Topic Modeling](notebooks/text_mining/text_mining.ipynb) — Original named entity recognition, entity relationships, POS tagging, chunking, semantic similarity and topic modeling.
- [ABC News Headline Mining and Topic Modeling](notebooks/text_mining/abc_news_topic_modeling.ipynb) — Original corpus inspection, temporal aggregation, term frequencies, POS tagging, eight-topic LDA and t-SNE visualization.

### Healthcare NLP

- [Medical Named Entity Recognition and Relationships](notebooks/healthcare_nlp/medical_ner.ipynb) — Original medical annotated-data processing, spaCy NER training, processing CORD-19 research texts, counting conditions/pathogens/medicines, graph filtering, Sankey visualization and interactive entity exploration.

### Knowledge Graphs and LLMs

- [Knowledge Graphs and LLMs for E-commerce Recommendations](notebooks/knowledge_graphs/kg_llm_ecommerce_recommendations.ipynb) — Original Spark/GraphFrames graph construction, graph visualizations, extraction of triples, and multiple hosted-LLM question-answering and product-recommendation prompts with their stored responses.

### Multimodal Learning

- [Memotion Multimodal Sentiment Analysis](notebooks/multimodal_learning/memotion_multimodal_analysis.ipynb) — Original Memotion image/text workflow, ResNet50 visual branch, text encoder, multimodal fusion, training and evaluation code.
- [Multimodal Entailment with Keras](notebooks/multimodal_learning/multimodal_entailment_keras.ipynb) — Original paired-image/text processing, pretrained BERT encoder, visual encoder, projection layers, multimodal model, training/evaluation.
- [Shopee Multimodal Product Search](notebooks/multimodal_learning/shopee_multimodal_search.ipynb) — Original product matching dataset exploration, SentenceTransformer and MobileNet embeddings, concatenated representations, nearest-neighbor search, and gallery/query visualizations.

### Deep Learning for NLP

- [Word-Level Binary Text Classification](notebooks/deep_learning/word_level_binary_classification.ipynb) — Original SMS ham/spam example with word-tokenization, vocabulary and recurrent neural classifier, including training and test results.
- [Character-Level Multiclass Text Classification](notebooks/deep_learning/character_level_multiclass_classification.ipynb) — Original PyTorch character-level recurrent network for classifying names by language, including preprocessing, training and evaluation plots.
- [GloVe Embeddings: Similarity and Analogies](notebooks/deep_learning/glove_embeddings_analogies.ipynb) — Original GloVe vector inspection, nearest-word comparison and analogy calculations.
- [German-to-English Seq2Seq Translation](notebooks/deep_learning/seq2seq_language_translation.ipynb) — Original encoder–decoder recurrent neural translation pipeline, vocabulary processing and training/evaluation examples.

### Applied Machine Learning

- [Social Network Ads: Logistic Regression](notebooks/applied_machine_learning/social_network_ads_logistic_regression.ipynb) — Original structured advertisement dataset, train/test split, logistic regression, prediction, decision function and classification metrics.

## Fresh execution checks

- [ABC News: corpus analysis and LDA](validation/abc_news_reexecution.ipynb) — new results from 1,103,663 real headlines (2003–2017) and an LDA model on 10,000 sampled headlines.
- [E-commerce graph structure](validation/kg_graph_verification.ipynb) — new checks of the 42 vertices and 69 edges defined in the KG/LLM notebook.

These are supplemental partial executions, not full end-to-end reruns of the original studies. Twenty-three of the 24 original notebooks have saved outputs; Memotion has none. Historical metrics remain historical.

## Reproduce the experiments

- [Data and model setup](docs/data_setup.md)
- [Execution and reproducibility guide](docs/execution.md)
- [Notebook-by-notebook curation report](docs/curation.md)
- [Machine-readable manifest](docs/curation_manifest.json)

The original ABC News archive and supporting artifacts from the supplied project are retained. Other datasets, pretrained weights and credentials are not bundled. Check the source terms and data sensitivity before sharing or reusing any data or historical outputs.
