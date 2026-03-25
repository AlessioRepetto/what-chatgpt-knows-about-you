# What ChatGPT Knows About You

!\[header](images/banner\_ai.jpg)

## Overview

This project applies NLP, unsupervised learning, and network analysis to investigate the personal data that ChatGPT stores about its users through its memory feature.

The dataset was collected through a survey of 31 participants, who were asked to retrieve and share the information that ChatGPT had memorised about them. The 138 unique items collected were semantically clustered into 29 topics and classified against the GDPR sensitive data taxonomy, combining embedding-based methods with co-occurrence network analysis.

The objective is to understand **what types of personal data are shared with and retained by a conversational AI**, how sensitive that data is under European regulation, and what structural patterns emerge across users in terms of topic co-occurrence.

## Objectives

* Map the types of information memorised by ChatGPT across a sample of users
* Cluster raw memorised items into interpretable semantic topics using unsupervised learning
* Classify topics against GDPR data categories using zero-shot seed-embedding similarity
* Perform user-level and topic-level exploratory analysis
* Identify the most widespread, central, and structurally influential topics through network analysis
* Assess demographic patterns in data sharing behaviour (age, chatbot usage habits)

## Dataset

The dataset consists of 31 survey responses collected from users with ChatGPT memory enabled or disabled.

Each respondent was asked to query ChatGPT directly using a structured prompt to extract their memorised data in JSON format. The dictionary keys were extracted and used as the raw items for analysis.

|Column|Description|
|-|-|
|`Informations memorized by ChatGPT`|Pipe-separated list of memorised items, or `none`|
|`Age`|Respondent age|
|`Use other chatbots too`|Whether the user also uses other LLM tools|
|`At least 10 chats with ChatGPT`|Proxy for habitual usage pattern|

The 138 unique raw items were grouped into **29 semantic topics** and subsequently mapped to **21 GDPR data categories** — 11 general personal data categories and 10 special categories under Art. 9 GDPR.

## Methodology

The analysis follows a structured pipeline.

### Exploratory Data Analysis

Initial analysis of the sample revealed that most active-memory users share between 5 and 7 distinct sensitive data categories. Behavioral and consumer data are the most widespread, followed by employment and location-related information. Age appears to influence the type of data shared, with younger users more focused on personal interests and older users on work-related topics.

### Semantic Embedding and Clustering

Each memorised item was encoded using `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, a multilingual model chosen to handle the mixed Italian/English nature of the raw data. The optimal number of clusters (K=29) was selected via a Silhouette Score sweep over the range K∈\[10,70].

Cluster labels were assigned manually after visual inspection of WordCloud plots for each group.

!\[clusters](images/wordclouds.png)

### GDPR Classification via Seed Embeddings

Rather than using a labelled classifier, each GDPR data category is represented by a hand-curated list of seed terms. The mean embedding of these terms serves as a semantic prototype, and each memorised item is assigned to the categories whose prototype it is most similar to — subject to an absolute similarity threshold and a within-top-K relative threshold.

This approach avoids the need for labelled training data while remaining semantically grounded.

### Co-occurrence Network Analysis

A co-occurrence graph was constructed by connecting topics that appear together in the same user's memorised data. Edge weight represents the number of users sharing both topics. Three centrality metrics were computed:

* **Degree** — most widespread topics, co-occurring with the greatest number of others
* **Betweenness** — topics acting as semantic bridges between different areas
* **Eigenvector** — most structurally influential topics

!\[network](images/network.png)

## Key Findings

**User and data distribution**

* 21 of 31 users had ChatGPT memory enabled
* Most active-memory users shared between 5 and 7 distinct sensitive data categories
* Behavioral data and consumer habits are present in almost all active-memory users

**Demographic patterns**

* Younger users more frequently discuss personal interests
* Older users more frequently share work and career information

**Network structure**

* Three topics emerged as simultaneously widespread, central, and structurally influential: **technological preferences**, **education**, and **companion**
* Personal interests, daily life, and languages orbit closely around this core
* Some topics — job specifics, goals, sport — form niche clusters with limited cross-user co-occurrence

**GDPR relevance**

* Ethnic origin can in several cases be indirectly inferred from stored language preferences
* The breadth and sensitivity of memorised data highlights the importance of transparent data governance in conversational AI systems

## Repository Structure

```
what-chatgpt-knows-about-you/
│
├── notebook/
│   └── survey\_analysis.ipynb
│
├── data/
│   └── results.csv
│
├── images/
│   ├── banner\_ai.jpg
│   ├── wordclouds.png
│   └── network.png
│
├── scripts/
│   ├── \_\_init\_\_.py
│   ├── eda\_utils.py
│   └── gdpr\_data.py
│
├── requirements.txt
│
└── README.md
```

The `scripts/` package is imported directly by the notebook. `eda\_utils.py` contains reusable EDA helper functions; `gdpr\_data.py` holds the GDPR taxonomy and seed term lists used for classification.

## Requirements and Dependencies

Dependencies cover both the analytical workflow and the NLP pipeline:

* Data exploration and visualization: `pandas`, `numpy`, `matplotlib`, `seaborn`, `wordcloud`
* Semantic embedding: `sentence-transformers`, `transformers`, `torch`
* Clustering and dimensionality reduction: `scikit-learn`
* NLP utilities: `nltk`
* Network analysis: `networkx`
* Statistics: `scipy`

## Skills Demonstrated

* Natural language processing and semantic embeddings
* Unsupervised learning and cluster analysis
* Zero-shot classification via embedding similarity
* Exploratory data analysis
* Network and graph analysis
* GDPR data taxonomy and privacy-aware design
* Survey design and data collection methodology

## Author

Alessio Repetto

GitHub: [https://github.com/AlessioRepetto](https://github.com/AlessioRepetto)

LinkedIn: [https://www.linkedin.com/in/alessiorepetto/](https://www.linkedin.com/in/alessio-repetto-75baa1333/)

