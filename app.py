# # Invoice extractor

from dotenv import load_dotenv

load_dotenv()  # It will load all env variables from .env

import streamlit as st 
import os 
from PIL import Image 
import google.generativeai as genai 

# # Configuring API key 

genai.configure(api_key= os.getenv("GOOGLE_API_KEY"))





def get_gemini_response(input, prompt):
    model = genai.GenerativeModel(model_name="gemini-2.5-pro")
    response = model.generate_content(
        contents=[input, prompt]
    )
    return response.text

# def get_gemini_response(input, image, prompt):
#     model = genai.GenerativeModel(model_name="gemini-2.5-pro")
#     response = model.generate_content(
#         contents=[input, image[0], prompt]
#     )
#     return response.text



# def input_image_setup(uploaded_file):
#     if uploaded_file is not None:
#         # Read the file into bytes
#         bytes_data = uploaded_file.getvalue()

#         image_parts = [
#             {
#                 "mime_type": uploaded_file.type,  # Get MIME type
#                 "data": bytes_data
#             }
#         ]
#         return image_parts
#     else:
#         raise FileNotFoundError("No file uploaded")





## initialize our streamlit app
st.set_page_config(page_title="Invoice Extractor")

st.header("Gemini Application")
input = st.text_input("Input Prompt: ", key="input")
# uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
# image = ""

# if uploaded_file is not None:
#     image = Image.open(uploaded_file)
#     st.image(image, caption="Uploaded Image.", use_column_width=True)

submit = st.button("Process essay....")
input_prompt = '''
     You are an expert in understanding essays. You will have an input image consisting an essay 
     and you have to improve it. You will provide suggestions 
      to the author and also you will return an improved essay and
       that should be highly accurate and award winning.
'''

#If submit is clicked
if submit:
    # image_data = input_image_setup(uploaded_file)
    response = get_gemini_response(input,input_prompt)

    st.subheader("Response... ")
    st.write(response)


#https://github.com/QamarRaza92/Orbit_Assignment_Solution.git



# git init
# git add .
# git commit -m "Initial commit"
# git branch -M main
# git remote add origin https://github.com/QamarRaza92/Orbit_Assignment_Solution.git
# git push -u origin main
