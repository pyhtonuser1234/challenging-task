# Air Quality Level Classifier Based on AQI

This README provides an overview of the project detailed in **aqi_project_report.docx**.

## 📌 Project Title
**Air Quality Level Classifier Based on AQI**

## 📄 Project Description
This project classifies air quality using the **Air Quality Index (AQI)**.  
Both **rule‑based** and **machine‑learning (Decision Tree)** approaches are used to categorize AQI values into standard air‑quality levels.

The report source: fileciteturn1file0

---

## 📚 Contents of the Project
- AQI category definitions  
- Rule-based AQI classification  
- Synthetic dataset generation  
- Decision Tree Classifier (max_depth=3)  
- Model accuracy, confusion matrix, and learned decision rules  
- Code screenshots and console outputs  
- Conclusions and future improvements  

---

## 🧠 Methodology Summary
1. **AQI Categories Used**
   - Good (0–50)
   - Moderate (51–100)
   - Unhealthy for Sensitive Groups (101–150)
   - Unhealthy (151–200)
   - Very Unhealthy (201–300)
   - Hazardous (301–500)

2. **Dataset**
   - 600 synthetic AQI samples  
   - Class distribution included in the main report  

3. **Model**
   - DecisionTreeClassifier(max_depth=3)  
   - Achieved **0.80 accuracy**

4. **Outputs Provided**
   - Confusion matrix  
   - Classification report  
   - Decision tree rules  
   - Console-based menu interactions  

---

## ▶️ How to Run the Code
1. Install dependencies:
   ```bash
   pip install numpy pandas scikit-learn matplotlib
   ```

2. Run the python script:
   ```bash
   python aqi_classifier.py
   ```

3. Choose an option from the menu:
   - **1** → Rule-based classification  
   - **2** → ML-based prediction  
   - **3** → Visual outputs  

---

## 📊 Results Summary
- Decision Tree Accuracy: **80%**
- Rules align well with official AQI category boundaries.

---

## 🔮 Future Enhancements
- Use real-world pollutant data (PM2.5, NO₂, O₃, etc.)
- Utilize advanced ML models (Random Forest, XGBoost)
- Build a live AQI monitoring dashboard or app
- Integrate IoT air sensors for real-time data collection  

---

## 📝 Author & Course Info
Prepared as part of the **Vityarthi Project** for  
**Introduction to Problem Solving and Programming**.

---

