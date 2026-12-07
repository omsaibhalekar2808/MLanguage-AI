
# 🌐 MLanguage AI

<div align="center">

<img src="static/logo.png" alt="MLanguage AI Logo" width="180">

### AI-Powered Multilingual Language Detection

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?logo=flask)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Naive_Bayes-orange)
![Accuracy](https://img.shields.io/badge/Test_Accuracy-97.29%25-brightgreen)
![Languages](https://img.shields.io/badge/Languages-57-blueviolet)
![Model Size](https://img.shields.io/badge/Model_Size-4.03_MB-yellow)
![Render](https://img.shields.io/badge/Hosting-Render-purple?logo=render)
![License](https://img.shields.io/badge/License-MIT-green)

**Detect languages instantly using Artificial Intelligence and Machine Learning.**

[🚀 Live Demo](https://mlanguage-ai.onrender.com/) • [📂 GitHub Repository](https://github.com/omsaibhalekar2808/MLanguage-AI)

</div>

---

## 🌐 Live Demo

### [🚀 Launch MLanguage AI](https://mlanguage-ai.onrender.com/)

> The application is configured for hosting on Render's free tier.
> Initial loading may take some time due to server cold starts.

---

## 📖 About the Project

MLanguage AI is an AI-powered multilingual language detection application developed using Python, Flask, and Multinomial Naive Bayes.

The application identifies the language of user-entered text and displays prediction results with confidence percentages through a futuristic and responsive web interface.

It uses character-based text vectorization to recognize multilingual text, including languages such as Japanese, Chinese, Korean, Hindi, Marathi, and Thai.

The machine learning model is trained locally and saved using Joblib, allowing the web application to load the pretrained model without retraining it every time the server starts.

The project demonstrates the practical implementation of Artificial Intelligence, Machine Learning, Natural Language Processing (NLP), Web Development, and Cloud Deployment.

---

## 📊 Model Performance

| Metric | Result |
|---|---|
| Test Accuracy | 97.29% |
| Supported Languages | 57 |
| Saved Model Size | 4.03 MB |
| Machine Learning Algorithm | Multinomial Naive Bayes |
| Feature Extraction | CountVectorizer |
| Model Storage | Joblib |
| Training Data | 67% |
| Testing Data | 33% |
| Hosting Platform | Render |
| Hosting Plan | Free Tier |

> The reported accuracy is based on the held-out testing dataset. Real-world prediction accuracy may vary depending on the input text and dataset quality.

---

## ✨ Features

### 🧠 Artificial Intelligence and Machine Learning

- Supports 57 languages.
- Machine learning-based language classification.
- 97.29% test accuracy.
- Character-based text recognition.
- Prediction confidence percentage.
- Top three language predictions.
- Pretrained machine learning model.
- Automatic model accuracy evaluation during training.
- Automatic supported language count.
- Optimized model loading using Joblib.

### 🎨 User Interface

- Futuristic and modern web interface.
- Dark and light modes.
- Responsive website design.
- Animated background and interface.
- Real-time character counter.
- Visual confidence indicator.
- Clear text functionality.
- Keyboard shortcut support.
- Desktop and mobile-friendly layout.

### ⚙️ Application Features

- Command-line interface (CLI).
- Flask-based REST API.
- Input validation and error handling.
- Maximum input length of 5,000 characters.
- No external AI API key required.
- Local language detection support.
- Pretrained model loading for faster startup.
- Cloud deployment configuration using Render.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| NumPy | Numerical operations |
| Pandas | Dataset processing |
| Scikit-learn | Machine learning |
| SciPy | Scientific computing |
| Joblib | Model saving and loading |
| Flask | Web framework and REST API |
| Gunicorn | Production web server |
| HTML5 | Website structure |
| CSS3 | Website design and animations |
| JavaScript | Interactive functionality |
| Git | Version control |
| GitHub | Source code hosting |
| Render | Cloud hosting |

---

## 🧠 Machine Learning

### Model Configuration

| Parameter | Configuration |
|---|---|
| Algorithm | Multinomial Naive Bayes |
| Text Vectorization | CountVectorizer |
| Analyzer | Character-based |
| N-gram Range | (1, 3) |
| Maximum Features | 150,000 |
| Training Data | 67% |
| Testing Data | 33% |
| Random State | 42 |
| Supported Languages | 57 |
| Test Accuracy | 97.29% |
| Model Format | .joblib |

### Why Multinomial Naive Bayes?

Multinomial Naive Bayes is a probabilistic machine learning algorithm commonly used for text classification.

It was selected because of its:

- Fast training and prediction.
- Suitability for text classification.
- Efficient handling of numerical text features.
- Relatively low computational requirements.
- Ability to calculate class probabilities.
- Compatibility with multilingual text classification.

### Why Character-Based Vectorization?

Character-based vectorization identifies patterns within individual characters and groups of characters instead of relying only on complete words.

This helps recognize languages that use different writing systems and languages that do not consistently separate words using spaces.

---

## ⚙️ How It Works

### Phase 1: Model Training

1. Load the multilingual dataset.
2. Remove missing values.
3. Correct inconsistent language labels.
4. Remove duplicate records.
5. Split the dataset into training and testing data.
6. Fit CountVectorizer using the training data.
7. Transform text into numerical features.
8. Train the Multinomial Naive Bayes model.
9. Evaluate the model using testing data.
10. Calculate model accuracy.
11. Calculate the number of supported languages.
12. Save the trained model and vectorizer using Joblib.

### Phase 2: Language Detection

1. Start the Flask web application.
2. Load the pretrained model and vectorizer.
3. Accept text input from the user.
4. Validate the input.
5. Transform the input into numerical features.
6. Predict the language.
7. Calculate prediction confidence.
8. Identify the top three language predictions.
9. Display the results through the web interface.

---

## 🏗️ System Architecture

### Model Training Architecture

```mermaid
flowchart TD
    A[Multilingual Dataset] --> B[Dataset Preprocessing]
    B --> C[Training and Testing Split]
    C --> D[CountVectorizer]
    D --> E[Multinomial Naive Bayes]
    E --> F[Model Evaluation]
    F --> G[Save Model Using Joblib]
    G --> H[model.joblib]
```

### Web Application Architecture

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Flask REST API]
    C --> D[Input Validation]
    D --> E[CountVectorizer]
    E --> F[Pretrained ML Model]
    G[model.joblib] --> E
    G --> F
    F --> H[Language Prediction]
    H --> I[Confidence and Top 3 Predictions]
    I --> B
```

---

## 📸 Screenshots

### 🌙 Dark Mode

![Dark Mode](screenshots/Dark-mode.jpeg)

### ☀️ Light Mode

![Light Mode](screenshots/Light-mode.jpeg)

### 🎯 Language Detection Result

![Detection Result](screenshots/detection-result.jpeg)

---

## 📂 Project Structure

```text
MLanguage-AI/
│
├── app.py
├── language.py
├── train_model.py
├── model.joblib
├── language.csv
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── static/
│   └── logo.png
│
├── templates/
│   └── index.html
│
└── screenshots/
    ├── Dark-mode.jpeg
    ├── Light-mode.jpeg
    └── detection-result.jpeg
```

### File Description

| File | Description |
|---|---|
| app.py | Flask web application and prediction API |
| language.py | Command-line language detection program |
| train_model.py | Machine learning model training and evaluation |
| model.joblib | Saved machine learning model and vectorizer |
| language.csv | Multilingual training dataset |
| requirements.txt | Required Python libraries |
| index.html | Website interface, styling, and functionality |
| logo.png | Application logo |
| README.md | Project documentation |
| LICENSE | MIT software license |
| .gitignore | Files excluded from Git tracking |

> The dataset must be obtained separately from an authorized source until its redistribution permission is confirmed.

---

## 🚀 Installation

### Prerequisites

- Python 3.11.
- pip package manager.
- Git (optional).
- A modern web browser.

### Step 1: Clone the Repository

```bash
git clone https://github.com/omsaibhalekar2808/MLanguage-AI.git
```

Navigate to the project directory:

```bash
cd MLanguage-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
python -m pip install -r requirements.txt
```

### Step 4: Prepare the Machine Learning Model

If an authorized copy of `model.joblib` is already available in the project directory, skip this step.

Otherwise, obtain an authorized copy of `language.csv`.

The CSV file must contain the following columns:

- `Text`
- `language`

Place the dataset in the project's root directory.

Train the model using:

```bash
python train_model.py
```

Example training output:

```text
Loading dataset...
Vectorizing text...
Training model...
Model Accuracy: 97.29 %
Supported Languages: 57
Saving trained model...
Model saved successfully!
```

A new file named `model.joblib` will be generated automatically.

The reported accuracy may vary if the dataset or training configuration changes.

### Step 5: Run the Web Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

The application loads the saved machine learning model without retraining it.

### Step 6: Run the Command-Line Version (Optional)

Ensure that an authorized copy of `language.csv` is available if using the original CLI implementation.

```bash
python language.py
```

Enter text to detect its language or type `exit` to close the program.

---

## 🔌 REST API

The Flask backend provides an API endpoint for language detection.

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Opens the web application |
| POST | /api/analyze | Analyzes text and predicts its language |

### Example Request

```json
{
    "text": "Hello, how are you?"
}
```

### Example Response

```json
{
    "language": "English",
    "confidence": 98.50,
    "matches": [
        {
            "language": "English",
            "confidence": 98.50
        },
        {
            "language": "French",
            "confidence": 1.00
        },
        {
            "language": "German",
            "confidence": 0.50
        }
    ]
}
```

> The confidence values and alternative predictions above are illustrative examples. Actual results depend on the trained model and input text.

---

## 💬 Example Inputs

| Input Text | Expected Language |
|---|---|
| Hello, how are you? | English |
| नमस्ते, आप कैसे हैं? | Hindi |
| मला नवीन भाषा शिकायला आवडते. | Marathi |
| Bonjour, comment allez-vous ? | French |
| Ich lerne gerne neue Sprachen. | German |
| 私は日本語を勉強しています。 | Japanese |
| 人工智能正在改变我们的生活。 | Chinese |
| 저는 새로운 언어를 배우고 있습니다. | Korean |
| Hola, ¿cómo estás? | Spanish |
| Привет, как дела? | Russian |
| مرحبا، كيف حالك؟ | Arabic |
| สวัสดี คุณสบายดีไหม | Thai |
| Ciao, come stai? | Italian |
| Olá, como você está? | Portuguese |
| Merhaba, nasılsın? | Turkish |

---

## 📊 Dataset

MLanguage AI uses a multilingual dataset obtained through a Machine Learning and Natural Language Processing (NLP) educational project shared by TheiScale.

The original educational dataset contains 22 languages with 22,000 text samples, including 1,000 samples per language.

The dataset was expanded with additional multilingual text samples generated using Claude AI to improve language coverage.

The resulting trained model supports 57 languages.

### Dataset Sources

- [Likely Original Kaggle Dataset — Language Identification](https://www.kaggle.com/datasets/basilb2s/language-detection)
- [TheiScale GitHub Repository](https://github.com/TheiScale/YouTube-Video-Notes)
- [Original Language Detection Project](https://github.com/TheiScale/YouTube-Video-Notes/tree/main/Machine%20Learning%2BNLP%20Project%20Language%20Detection)
- [Original YouTube Tutorial](https://youtu.be/TGsQMZF30ho)
- Additional multilingual samples: Generated using Claude AI.
- Dataset integration and preprocessing: Omsai Bhalekar.

### Dataset Preprocessing

- Removal of missing values.
- Correction of inconsistent language labels.
- Removal of duplicate records.
- Integration of additional multilingual samples.
- Training and testing data separation.
- Character-based text vectorization.

### Dataset License

The identified Kaggle dataset is listed under the CC0 1.0 Universal Public Domain dedication.

The dataset's characteristics closely match the dataset shared through TheiScale's educational project. However, exact dataset equivalence is pending verification.

CC0 generally permits the use, modification, and redistribution of covered material, subject to applicable third-party rights.

For more information, visit:

[CC0 1.0 Universal — Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/)

The MIT License of MLanguage AI applies separately to its original source code and does not automatically grant rights to third-party datasets.

Dataset and trained model distribution remain subject to applicable permissions and terms.

---

## ☁️ Cloud Deployment

MLanguage AI is configured for cloud deployment using Render.

### Deployment Configuration

| Setting | Configuration |
|---|---|
| Hosting Platform | Render |
| Runtime | Python 3 |
| Python Version | 3.11.9 |
| Instance Type | Free |
| Region | Singapore |
| Available RAM | 512 MB |
| Production Server | Gunicorn |
| Model Loading | Joblib |
| Git Branch | main |

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn --workers 1 --timeout 180 --bind 0.0.0.0:$PORT app:app
```

### Deployment Optimization

The original application trained the machine learning model every time the web server started.

This required significant memory and caused an out-of-memory error on Render's free hosting instance.

To reduce startup resource requirements, the application was redesigned to:

- Train the machine learning model locally.
- Save the trained model and vectorizer using Joblib.
- Load the pretrained model during server startup.
- Avoid unnecessary retraining.
- Reduce expected startup time and memory consumption.
- Use a single Gunicorn worker.

The saved model has a compressed file size of approximately 4.03 MB.

Actual runtime memory consumption is higher than the compressed file size.

---

## ⚠️ Limitations

- Very short text may produce inaccurate predictions.
- Mixed-language sentences may be difficult to classify.
- Unsupported languages may be incorrectly classified.
- Random or meaningless text containing recognizable characters may produce predictions.
- Confidence percentages are model estimates, not guarantees of correctness.
- Prediction accuracy depends on dataset quality.
- AI-generated training samples may contain inaccuracies.
- The reported test accuracy may not represent all real-world inputs.
- The application performs language detection, not language translation.
- Render's free hosting tier may experience cold starts.
- Free hosting resources may limit simultaneous requests.

---

## 🔮 Future Improvements

- Improve real-world prediction accuracy.
- Add more supported languages.
- Add voice-based language detection.
- Improve detection of short sentences.
- Improve mixed-language detection.
- Improve unsupported language detection.
- Add language detection history.
- Add multilingual user interface support.
- Add automatic language code identification.
- Add batch text language detection.
- Add document-based language detection.
- Improve confidence calibration.
- Add automated application testing.
- Further optimize model memory consumption.
- Improve cloud deployment performance.

---

## 🙏 Acknowledgements

- **Basil B2S** — Publisher of the likely original Kaggle dataset.
- **TheiScale** — Educational tutorial and dataset resource.
- **Claude AI** — Additional multilingual dataset samples.
- **Scikit-learn** — Machine learning framework.
- **Flask** — Web application framework.
- **NumPy and Pandas** — Data processing and numerical operations.
- **Joblib** — Machine learning model serialization.
- **Gunicorn** — Production web server.
- **Render** — Cloud hosting platform.
- **GitHub** — Source code hosting and version control.

---

## 📜 License

- **Source Code:** Licensed under the MIT License.
- **Identified Kaggle Dataset:** CC0 1.0 Universal (Public Domain).
- **Additional Dataset Samples:** Generated using Claude AI, subject to applicable terms.

The exact match between the original dataset and the identified Kaggle dataset is pending verification.

See the [LICENSE](LICENSE) file for the software license.

See the [CC0 Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/) for dataset licensing information.

---

## 👨‍💻 Developer

<div align="center">

### Omsai Bhalekar

Artificial Intelligence | Machine Learning | Python | Web Development

[![GitHub](https://img.shields.io/badge/GitHub-Omsai_Bhalekar-black?logo=github)](https://github.com/omsaibhalekar2808)

[![Live Demo](https://img.shields.io/badge/Live_Demo-MLanguage_AI-blueviolet?logo=render)](https://mlanguage-ai.onrender.com/)

**MLanguage AI — Machine Learning and Natural Language Processing Project**

---

⭐ If you find this project useful, consider starring the repository!

**Made with Python, Machine Learning, and Curiosity.**

Copyright © 2026 Omsai Bhalekar

</div>
