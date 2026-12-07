# 🌐 MLanguage AI

![MLanguage AI](static/logo.png)

## 📖 About the Project

MLanguage AI is an AI-powered multilingual language detection application developed using Python, Flask, and Multinomial Naive Bayes.

The application identifies the language of user-entered text and displays prediction results with confidence percentages through a futuristic web interface.

It uses character-based text vectorization to improve the recognition of multilingual text, including Japanese, Chinese, and Thai.

## ✨ Features

- Multilingual language detection.
- Machine learning-based language classification.
- Character-based text recognition.
- Prediction confidence percentage.
- Top three language predictions.
- Dark and light modes.
- Modern and responsive web interface.
- Command-line interface (CLI).
- Animated user interface.
- Real-time character counter.
- Input validation and error handling.
- Maximum input length of 5,000 characters.
- Automatic model accuracy evaluation.
- Automatic supported language count.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| NumPy | Numerical operations |
| Pandas | Dataset processing |
| Scikit-learn | Machine learning |
| Flask | Web framework |
| HTML5 | Website structure |
| CSS3 | Website design and animations |
| JavaScript | Interactive functionality |

## 🧠 Machine Learning

| Parameter | Configuration |
|---|---|
| Algorithm | Multinomial Naive Bayes |
| Text vectorization | CountVectorizer |
| Analyzer | Character-based |
| N-gram range | (1, 3) |
| Maximum features | 150,000 |
| Training data | 67% |
| Testing data | 33% |
| Random state | 42 |
| Supported languages | Calculated automatically during training |

### How It Works

1. Load the multilingual dataset.
2. Remove missing values.
3. Correct inconsistent language labels.
4. Remove duplicate records.
5. Split the dataset into training and testing data.
6. Fit CountVectorizer using the training data.
7. Transform text into numerical features.
8. Train the Multinomial Naive Bayes model.
9. Evaluate the model accuracy using testing data.
10. Accept and validate text input from the user.
11. Transform the user input into numerical features.
12. Predict the language using the trained model.
13. Calculate prediction confidence.
14. Display the predicted language and top three language predictions.

## 📸 Screenshots

### 🌙 Dark Mode

![Dark Mode](screenshots/Dark-mode.jpeg)

### ☀️ Light Mode

![Light Mode](screenshots/Light-mode.jpeg)

### 🎯 Language Detection Result

![Detection Result](screenshots/detection-result.jpeg)

## 📂 Project Structure

```text
MLanguage-AI/
├── app.py
├── language.py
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

Note: The dataset must be obtained separately until its redistribution permission is confirmed.

## 🚀 Installation

### Prerequisites

- Python 3.11 or a compatible version.
- pip package manager.
- A modern web browser.

### Step 1: Install Dependencies

Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

### Step 2: Prepare the Dataset

Ensure that an authorized copy of `language.csv` is available in the project's root directory.

The CSV file must contain the following columns:

- `Text`
- `language`

### Step 3: Run the Web Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

The machine learning model will be trained automatically when the application starts.

### Step 4: Run the Command-Line Version (Optional)

```bash
python language.py
```

Enter text to detect its language or type `exit` to close the program.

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

## 📊 Dataset

MLanguage AI uses a multilingual dataset obtained through a machine learning and Natural Language Processing (NLP) educational project shared by TheiScale.

The original educational dataset contains 22 languages with 22,000 text samples, including 1,000 samples per language.

The dataset was expanded with additional multilingual text samples generated using Claude AI to improve language coverage.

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
- Addition of multilingual text samples.
- Character-based text vectorization.

### Dataset License

The identified Kaggle dataset is listed under the CC0 1.0 Universal Public Domain dedication.

The dataset's characteristics closely match the dataset shared through TheiScale's educational project. Exact dataset equivalence is pending verification.

CC0 generally permits the use, modification, and redistribution of covered material, subject to applicable third-party rights.

For more information, visit:

[CC0 1.0 Universal — Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/)

The MIT License of MLanguage AI applies separately to its original source code.

## ⚠️ Limitations

- Very short text may produce inaccurate predictions.
- Mixed-language sentences may be difficult to classify.
- Unsupported languages may be incorrectly classified.
- Random or meaningless text containing recognizable characters may produce predictions.
- Confidence percentages are model estimates, not guarantees of correctness.
- Prediction accuracy depends on dataset quality.
- AI-generated training samples may contain inaccuracies.
- The model is trained each time the application starts.
- The application performs language detection, not language translation.

## 🔮 Future Improvements

- Improve prediction accuracy.
- Add more supported languages.
- Add voice-based language detection.
- Improve detection of short sentences.
- Improve mixed-language detection.
- Improve unsupported language detection.
- Add detection history.
- Save the trained model for faster startup.
- Add multilingual user interface support.
- Deploy the application online.

## 🙏 Acknowledgements

- **Basil B2S** — Publisher of the likely original Kaggle dataset.
- **TheiScale** — Educational tutorial and dataset resource.
- **Claude AI** — Additional multilingual dataset samples.
- **Scikit-learn** — Machine learning framework.
- **Flask** — Web application framework.
- **NumPy and Pandas** — Data processing and numerical operations.

## 📜 License

- **Source Code:** Licensed under the MIT License.
- **Identified Kaggle Dataset:** CC0 1.0 Universal (Public Domain).
- **Additional Dataset Samples:** Generated using Claude AI, subject to applicable terms.

The exact match between the original dataset and the identified Kaggle dataset is pending verification.

See the [LICENSE](LICENSE) file for the software license.

See the [CC0 Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/) for dataset licensing information.

## 👨‍💻 Developer

**Omsai Bhalekar**

MLanguage AI — Machine Learning and Natural Language Processing Project.

---

⭐ If you find this project useful, consider starring the repository!