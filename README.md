# 📄 Vision-Based Document Chatbot

A **Streamlit-based AI chatbot** that allows users to upload a document image and ask natural language questions about it. The chatbot combines **vision-based understanding** with **context-aware conversation**, enabling users to get accurate answers and maintain multi-turn discussions.

---

## 🌟 Project Overview

Traditional OCR tools extract text from documents but cannot answer questions or maintain conversation context. This project bridges that gap by providing:

- Image-based document understanding  
- Multi-turn chat with context memory  
- Real-time responses using a vision-enabled AI model  
- Interactive and user-friendly Streamlit interface  

Users can upload scanned documents or images and interact with them like a virtual assistant.

---

## 🏗️ Repository Structure

vision document chatbot
  - app.py # Main Streamlit application
  - requirements.txt # Python dependencies
  - .env # Environment variables (API key)
  - README.md # Project overview and startup guide
  - DOCUMENTATION.md # Detailed project documentation


---

## ⚡ Features

- Upload document images (PNG, JPG, JPEG)  
- Ask questions about the document  
- Context memory across multiple chat turns  
- Fast and responsive AI-based answers  
- Reset chat to start a new session  
- Clean and intuitive Streamlit interface  

---

## 🛠️ Installation & Setup

### 1. Prerequisites

- Python 3.9 or higher  
- OpenRouter API key  

---

### 2. Clone the Repository

```bash
git clone https://github.com/your-username/vision-document-chatbot.git
cd vision-document-chatbot
```
### 3. Install Dependencies 

```bash
pip install -r requirements.txt
```
### 4. Configure Environment Variables
Create a .env file in the project root:

```bash
OPENROUTER_API_KEY=your_openrouter_api_key
```
⚠️ Do not share or commit your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```
Open your browser at:
```arduino
http://localhost:8501
```
---

## How It Works

- Upload a document image (PNG/JPG)
- Ask questions related to the document
- The AI processes both the image and chat history to give contextual answers
- Follow-up questions maintain conversation context automatically
- Click Reset Chat to start with a new document

---

## ⚠️ Limitations

- Single document per chat session
- No OCR text extraction (vision reasoning only)
- Session memory resets on browser refresh

---

## 🛣️ Future Enhancements

- OCR-based text extraction
- Multi-document support
- Persistent memory with a database
- Highlighting answers directly on document images
- Multi-language support
- Cloud and mobile deployment

---

## 📜 License

This project is intended for educational and experimental purposes.
Ensure compliance with OpenRouter and model usage policies.

---

## 🤝 Contributing

Contributions are welcome.
Open issues or submit pull requests to improve the project.

---

## ✅ Declaration

This project was developed by the author with AI assistance for refactoring, debugging, and documentation. All design decisions, implementation, and understanding are the author’s own.

---
