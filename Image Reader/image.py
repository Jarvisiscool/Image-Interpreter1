import streamlit as st
import openai
from PIL import Image
import base64
import io
import os
from dotenv import load_dotenv

# Set your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

def encode_image(image):
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_bytes = buffered.getvalue()
    return base64.b64encode(img_bytes).decode()

def ask_image_question(image_b64, question):
    prompt = (
        "You are an expert image interpreter. "
        "Given the following image (base64 encoded) and a question, "
        "answer the question and provide a confidence level (0-100%). "
        "Format: Answer: <answer>. Confidence: <confidence>%.\n"
        f"Image: {image_b64}\n"
        f"Question: {question}\n"
    )
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200
    )
    return response.choices[0].message['content']

st.title("Image Interpreter with LLM")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
question = st.text_input("Ask a question about the image")

if uploaded_file and question:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    image_b64 = encode_image(image)
    with st.spinner("Interpreting image..."):
        answer = ask_image_question(image_b64, question)
    st.markdown("**Answer:**")
    st.write(answer)