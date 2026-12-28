# Curation Notes

The collection consolidates 24 historical notebooks into nine runnable technical notebooks. It is a modernization and selective adaptation, not an exact migration of original code or a reproduction of previous experiments.

| Historical notebook | Decision |
|---|---|
| NLP Fundamentos | Consolidated into text representation |
| NLP Mineracao de Texto | Selected text preprocessing and feature extraction consolidated into text representation; specialized tagging exercises omitted |
| NLP Aplicacoes | Deferred: pretrained transformer exercises require external weights and packages |
| Email Spam Support Vector Machines | Consolidated into spam detection |
| NLP Aplicacoes Email Spam | Consolidated into spam detection; legacy TorchText removed |
| demo01-BinaryTextClassification_Words | Consolidated into spam detection as a classical baseline; neural training not retained |
| Fake News Support Vector Machines | Adapted into news text classification, with stronger methodological caveats |
| Website Classification Random Forest | Random-forest text baseline consolidated into text classification |
| NLP Aplicacoes Sentiment Analysis | Consolidated into sentiment classification; legacy TorchText/spaCy removed |
| NLP Sentiment Analysis TF-IDF | Consolidated into sentiment classification |
| Sentiment Analysis Logistic Regression | Consolidated into sentiment classification |
| Sentiment Analysis Support Vector Machines | Consolidated into sentiment classification |
| NLP Sentiment Analysis Word2Vec | Deferred: pretrained embeddings absent; original vector averaging and scaling required revision |
| demo03-GLOVE_WordEmbeddings_Analogies_ClosestWords | Deferred: model download and legacy library dependency |
| demo04-SentimentAnalysis_PretrainedGloveEmbeddings | Deferred: pretrained weights and historical data missing |
| demo02-MulticlassTextClassification_Characters | Deferred: external name dataset and tutorial-specific neural training |
| demo05-LanguageTranslation_Seq2Seq_GermanToEnglish | Deferred: external parallel corpus and tutorial-specific neural training |
| NLP Mineracao ABC News | Adapted into headline mining and topic modeling; external corpus optional |
| NLP Mineracao Medical NER | Adapted into a supervised token classification and co-occurrence baseline; original spaCy and CORD-19 experiment not reproduced |
| KG_LLM_ecommerce_recommendations | Preserved illustrative graph and adapted evidence retrieval; LLM prompt construction only, no hosted calls |
| Shopee MultiModal Search | Adapted into an illustrative text/image fusion baseline; original pretrained encoders and marketplace dataset not reproduced |
| Memotion Multimodal Analysis | Deferred: annotated image corpus and deep-learning environment missing |
| NLP Mutimodal Keras | Deferred: network-fetched multimodal data, TensorFlow Hub and model weights |
| Social Network Ads Logistic Regression | Adapted into a synthetic tabular classification example |

## Artifact policy

- No original notebook outputs, cached HTML, graph export, pickle/tokenizer, historic Git metadata, or dataset ZIP is republished.
- No personal computer paths, API-key literals, hosted-model credentials, or Google Drive mounts are needed.
- Examples explicitly identify synthetic data. A curated baseline is not evidence of performance on the original data.
- Tutorials and external resources omitted from this release may be revisited after verifying provenance, redistribution terms, and a compatible environment.
- Preserve the historical source locally. Restore advanced neural and medical workflows separately when the actual datasets, models and provenance can be verified.

