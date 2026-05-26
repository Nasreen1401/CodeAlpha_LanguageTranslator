import tkinter as tk
from tkinter import scrolledtext
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

# Questions and Answers Database
faq = {
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a subset of AI.",
    "what is python": "Python is a programming language.",
    "what is nlp": "NLP means Natural Language Processing.",
    "who developed python": "Python was developed by Guido van Rossum."
}

questions = list(faq.keys())

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


# Function to get chatbot response
def get_response():
    user_input = user_entry.get().lower().strip()

    if user_input == "":
        return

    chat_area.insert(tk.END, "You: " + user_input + "\n")

    # Convert input to vector
    user_vector = vectorizer.transform([user_input])

    # Similarity check
    similarity = cosine_similarity(user_vector, question_vectors)

    best_match_index = similarity.argmax()
    best_score = similarity[0][best_match_index]

    # Threshold for exact answer
    if best_score > 0.5:
        best_question = questions[best_match_index]
        response = faq[best_question]
    else:
        response = "Sorry, I don't know the exact answer."

    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    # Clear input field
    user_entry.delete(0, tk.END)

    # Auto-scroll
    chat_area.yview(tk.END)


# Create Main Window
root = tk.Tk()
root.title("FAQ Chatbot")
root.geometry("500x600")
root.configure(bg="#f0f0f0")

# Title Label
title_label = tk.Label(
    root,
    text="🤖 FAQ Chatbot",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0",
    fg="#333"
)
title_label.pack(pady=10)

# Chat Display Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=55,
    height=25,
    font=("Arial", 11)
)
chat_area.pack(padx=10, pady=10)
chat_area.config(state="normal")

# Input Frame
input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(pady=10)

# Text Entry
user_entry = tk.Entry(
    input_frame,
    width=35,
    font=("Arial", 12)
)
user_entry.grid(row=0, column=0, padx=5)

# Send Button
send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    command=get_response
)
send_button.grid(row=0, column=1)

# Press Enter Key to Send
root.bind('<Return>', lambda event: get_response())

# Run App
root.mainloop()
