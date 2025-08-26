import streamlit as st
import google.generativeai as genai 
#page configure
st.set_page_config(page_title="DInoChat",page_icon="5")
st.title("t-rex explorer")
st.write("ask a dinosaur expert like ross geller powered by Gemini! ")
#input api
api_key=st.text_input("enter api key please to get t-rex info",type="password")
#user input
user_message=st.text_area("tell me your query student that you would like to know about dinosaurs","I am curious about t-rex like what is it heght and characteristics")
#button to work on
if st.button("Send message"):
    if api_key and user_message:
        try:
            genai.configure(api_key=api_key)
            model=genai.GenerativeModel("gemini-2.5-flash")
            chat=model.start_chat(history=[{"role":"user","parts":"you are a history proffessor with a PhD in archeiology and can tell about all dinosaures"}])
            st.success("Dino expert views are:")
            st.write(response.txt)
        except Exception as e:
            st.error(f"error came brother :{e}")
    else:
        st.warning("please enter api key and message if you want to know and vaish off your curiosity")

#If you would like to run this then write this command to run this program on cmd (make sure you are in that directory where this program is present)or vscode terminal cmd choosen - streamlit run filename.py 