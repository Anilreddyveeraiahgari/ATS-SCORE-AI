
# Machine Learning Experiments

## Resume and Job Description Semantic Matching

This module explores transformer-based sentence embeddings and domain-specific fine-tuning for resume and job description similarity analysis.

## Model Architecture

| Parameter | Configuration |
|---|---|
| Base Model | all-mpnet-base-v2 |
| Architecture | MPNet |
| Embedding Dimensions | 768 |
| Transformer Layers | 12 |
| Attention Heads | 12 |
| Framework | Sentence Transformers |
| Training Epochs | 10 |
| Batch Size | 16 |
| Training Steps | 130 |

## Dataset Distribution

| Dataset | Samples | Percentage |
|---|---:|---:|
| Training | 196 | 70% |
| Validation | 42 | 15% |
| Testing | 42 | 15% |
| Total | 280 | 100% |

## Development Pipeline

1. Resume and job description data preparation
2. Data cleaning and preprocessing
3. Pretrained sentence embedding generation
4. Semantic similarity analysis
5. Training pair preparation
6. Model fine-tuning
7. Model evaluation
8. Model serialization

## Recorded Model Performance

| Metric | Value |
|---|---:|
| Base Model MAE | 0.1946 |
| Fine-Tuned Model MAE | 0.0985 |
| Reported MAE Reduction | 49.37% |
| Final Validation Pearson Correlation | 0.7731 |
| Final Validation Spearman Correlation | 0.7676 |

The recorded results indicate reduced prediction error after fine-tuning. Further evaluation on a larger independent dataset is required to establish generalization performance.

## Notebook

[Semantic Embeddings and Analysis](notebooks/02_BERT_EMBEDDINGS.ipynb)

## Model Artifacts

The trained model, datasets and generated embeddings
are maintained separately from the public repository
due to file size and data privacy considerations.

## Integration Status

The fine-tuned MPNet model is an experimental component.

The deployed ATS-SCORE-AI application currently uses
all-MiniLM-L6-v2 for semantic similarity and Groq
for AI-powered structured information extraction.

## Developer

Anilreddy Veeraiahgari
