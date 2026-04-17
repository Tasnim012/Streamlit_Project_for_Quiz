import streamlit as st 
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

#Title
st.title("Note Summary and Quiz Generator", anchor=False)
st.markdown("Upload upto 3 images to generate Note Summary and Quizzes")
st.divider()

#Make Sidebar
with st.sidebar:
    st.header("Controls")
    
    #image
    images = st.file_uploader("Upload the photos of your note",
                              type=['png','jpg','jpeg'],
                              accept_multiple_files=True)
    
    pil_images = [Image.open(img) for img in images]
    if images:
        if (len(images) > 3):
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))
            for i, per_image in enumerate(images):
                with col[i]:
                    st.image(per_image)
                    
    #make choose option                
    selected_option = st.selectbox("Enter the Difficulty of your quiz",
                                   ("Easy", "Medium", "Hard"), index=None)
    
    pressed = st.button("Click the button to initiate AI", type="primary")

if pressed:
    if not images:
        st.error("You must uploaded 1 image")
    if not selected_option:
        st.error("You must select a difficulty")
        
    if images and selected_option:
        
        #Note
        with st.container(border=True):
            st.subheader("Your note")
            
            with st.spinner("AI is writing notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        
        #Audio
        with st.container(border=True):
            st.subheader("Audio Transcription")
            with st.spinner("AI is generate audio for you"):
                
                #clearing the markdown
                generated_notes = generated_notes.replace("#", "")
                generated_notes = generated_notes.replace("*", "")
                generated_notes = generated_notes.replace("-", "")
                generated_notes = generated_notes.replace("'", "")
                
                audio_transcript= audio_transcription(generated_notes)
                st.audio(audio_transcript)      
        
        #Quiz  
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) difficulty")
            with st.spinner("AI is making quiz for you"):
                quizzes = quiz_generator(pil_images,selected_option)
                st.markdown(quizzes) 
        
          
    