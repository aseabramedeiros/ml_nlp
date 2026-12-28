# Execution and reproducibility

## View saved results

Open the notebooks on GitHub or in JupyterLab. Historical code outputs are retained, including any recorded errors. Do not clear outputs or select Run All unless you are ready to reproduce the experiment and have secured the required inputs. Large notebooks and interactive plots may exceed GitHub's rendering limits; open them locally in that case.

## Verified fresh runs

Python 3.12.16 and the packages in [requirements-validation.txt](../requirements-validation.txt) were used for the two supplemental checks. The ABC News execution used the actual compressed corpus; the KG check used the exact embedded lists. Outputs are embedded in these notebooks.

From the repository root, create a fresh Python 3.12 environment (PowerShell):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-validation.txt
.\.venv\Scripts\python.exe -m pip install jupyterlab
.\.venv\Scripts\python.exe -m jupyter lab
```

Open either notebook in `validation/` and run its cells in order. The GloVe, TorchText, TensorFlow, spaCy, NLTK and Spark experiments are **not** validated with this environment.

## Original studies

Read the [data setup guide](data_setup.md), then create separate environments for incompatible families of libraries. Several notebooks use legacy APIs (e.g. TorchText Field/Iterator, spaCy training APIs and older Gensim APIs); compatible legacy packages or carefully validated migrations are required. Do not assume installing the latest version of every library will reproduce original experiments. Download required resources with their providers' instructions and permissions. LLM calls may incur costs and require authorized credentials; never commit secrets. Check study-specific constraints in the notebooks and [curation report](curation.md). 

The full original runs are pending the exact datasets, pretrained weights, legacy environments and, where relevant, external services. No fresh classifier metrics are claimed for those studies. New portability setup cells in the original notebooks are not yet validated by an end-to-end run.
