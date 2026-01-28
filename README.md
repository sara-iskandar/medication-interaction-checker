# 💊 Medication Interaction Checker

A simple web application that checks for potential drug interactions between two medications using the OpenFDA API.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- Check interactions between any two medications
- Real-time data from the FDA drug database
- Clean, responsive user interface
- Bi-directional interaction checking (checks both drugs)

## Demo

![Screenshot](screenshot.png)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/sara-iskandar/medication-interaction-checker.git
   cd medication-interaction-checker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser** and go to `http://127.0.0.1:5000`

## Usage

1. Enter the first medication name (e.g., "Naproxen")
2. Enter the second medication name (e.g., "Aspirin")
3. Click "Check Interactions"
4. View the results

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS
- **API:** OpenFDA Drug Label API

## API Reference

This project uses the [OpenFDA Drug Label API](https://open.fda.gov/apis/drug/label/) to fetch drug interaction data.

## ⚠️ Disclaimer

This tool is for **informational purposes only** and should not be used as a substitute for professional medical advice. Always consult a healthcare professional or pharmacist before making any decisions about your medications.

## Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -m 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Sara** - Software Engineer | AI/ML Enthusiast

---

⭐ If you found this project helpful, please give it a star!
