# Information Retrieval Project 3

## 📘 Project Overview
Information Retrieval Project 3 is a comprehensive system developed for implementing and testing core Natural Language Processing (NLP) and Information Retrieval (IR) techniques. The project is designed to process textual data, perform tokenization, stemming, and lemmatization to enhance search and document retrieval capabilities.

## 🎯 Objectives
The main objectives of this project include:
1.  To demonstrate proficiency in fundamental IR algorithms.
2.  To apply standard NLP preprocessing techniques (stop word removal, stemming, lemmatization) to unstructured text data.
3.  To build a functional prototype that handles document retrieval from a defined corpus.

## ✨ Main Features
*   **Advanced Text Preprocessing:** Utilizes industry-standard libraries (NLTK) for robust cleaning of text data.
*   **Morphological Analysis:** Implements both Porter Stemming and WordNet Lemmatization to reduce words to their root form, improving search precision.
*   **Document Indexing:** Capable of indexing documents based on identified keywords and terms.
*   **Corpus Handling:** Designed to process specialized document sets, including multilingual corpora (as evidenced by the included test files).

## ⚙️ Technologies and Libraries Used
*   **Language:** Python
*   **Core Libraries:** NLTK (Natural Language Toolkit), `collections`, `pickle`
*   **Data:** Includes example Reuters corpus data and Persian linguistic documents.

## 📂 Project Structure
The project repository is structured as follows:
*   `IR_Project3.py`: The main executable script containing the IR logic, NLP pipelines, and core functionalities.
*   `data.pkl`: Serialized project data or pre-processed models.
*   `اسناد بازیابی شده.txt`: A corpus file containing test documents used for evaluating the system's retrieval accuracy (Persian language).
*   `گزارش/`: Directory containing various report and temporary files (e.g., LaTeX/synctex files).
*   `.gitignore`: Specifies files and directories to be excluded from version control (e.g., `project3_venv/`, `*.pkl`, `__pycache__/`).

## 🚀 Installation and Setup
The project requires Python 3. The necessary dependencies must be installed from the provided requirements file.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/AlirezaVaghei85/Information-Retrieval-Project3
    cd Information-Retrieval-Project3
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: NLTK resources (like `punkt` and `reuters`) may need to be downloaded separately if not already present. Refer to the script's internal setup if necessary.*

## ▶️ How to Run the Project
Execute the main script from the project directory:
```bash
python IR_Project3.py
```
The script will initialize the IR pipeline, process the data, and perform search/retrieval operations based on the defined corpus.

## 📝 Usage Examples
The system is designed to query a corpus where documents are defined by a `docID` and associated terms.

Example Corpus Format (`اسناد بازیابی شده.txt`):
```
Query 1: oil price increase in international markets
docID: ['U.S.', 'OIL', 'DEPENDENCY', 'SEEN', 'RISING', 'TO', 'RECORD', 'LEVEL', 'The', 'United', 'States', "'", 'dependency', 'on', 'foreign', 'oil', 'sources', 'may', 'reach', 'record', 'levels', 'by', 'the', 'mid-1990s', ',', 'according', 'to', 'John', 'H.', 'Lichtblau', ',', 'president', 'of', 'Petroleum', 'Industry', 'Research', 'Associates', '.', 'Lichtblau', ',', 'speaking', 'at', 'an', 'alternative', 'energy', 'conference', 'here', ',']
```
*Note: Specific API usage details will be found within `IR_Project3.py`.*

## 🚧 Limitations and Future Improvements
*   **Scope:** The current implementation is focused on core IR algorithms and may lack advanced features like machine learning models for semantic search.
*   **Multilingual Support:** While test data includes Persian, comprehensive multilingual indexing requires further linguistic data integration.
*   **Scalability:** For large-scale production use, the current in-memory indexing structure would need to be replaced with a dedicated search engine (e.g., Elasticsearch, Solr).
