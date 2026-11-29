import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓StudyMate AI")
st.subheader("Your Personal AI-Poweered Study Assistant")

st.write(
    "Study smarter with AI Summarize notes,"
    "generate quizzes,improve answer and understand concepts."
)
st.divider()# draw a line or divide segment

feature=st.sidebar.selectbox(
    "Choose a Study Tool",
    [
        "Note Summarizer",
        "Quiz Generator",
        "Answer Improver",
        "Concept Explainer"
    ]
)

st.sidebar.write("---")
st.sidebar.info(
    "StudyMate AI helps students learn"
    "faster using Artificial Intelligence"
)

st.header(feature)
if feature =="Note Summarizer":
    st.write("Paste your study notes and get a short, easy-to-understand summary.")
elif feature =="Quiz Generator":
    st.write("Paste your notes and generate practice questions.")
elif feature =="Answer Improver":
    st.write("Enter your answer and let AI improve its quality.")
elif feature =="Concept Explainer":
    st.write("Enter a difficult topic and get a simple explanantion.")

with st.form("study_form"):
    if feature =="Note Summarizer":
        user_input=st.text_area(
            "Enter your study notes:",
            placeholder="Paste your notes here...",
            height=220
        )
    elif feature =="Quiz Generator":
        user_input=st.text_area(
            "Enter your study notes:",
            placeholder="Paste your notes here...",
            height=220
        )

        quiz_count=st.selectbox(
            "Number of questions",
            [5,10,15]
        )

        difficulty=st.selectbox(
            "Difficulty Level",
            ["Easy","Medium","Hard"]
        )
    elif feature =="Answer Improver":
        question=st.text_area(
            "Enter the original question(optional):",
            placeholder="What was the question?"
        )

        user_input=st.text_area(
            "Enter your answer:",
            placeholder="Write your answer here...",
            height=180
        )
    elif feature =="Concept Explainer":
        user_input=st.text_area(
            "Enter the topic or question:",
            placeholder="Example:Explain Machine Learning",
            height=150
        )

        level=st.selectbox(
            "Explanation level",
            ["Beginner","Intermediate","Advanced"]
        )

    generate=st.form_submit_button(
        "✨ Generate",
        use_container_width=True
    )
def create_prompt():

    if feature == "Note Summarizer":

        prompt = f"""
        You are an expert student study assistant.

        Task:
        Summarize the following study notes.
        
        Instructions:
        1. Identify the important points.
        2. Use simple and understandable language.
        3. Organize the summary using headings.
        4. Include important definitions and keywords.
        5. Do not add unrelated information.

        Study Notes:
        {user_input}
        
        Generate a clear and well- organized summary.
        """
    elif feature == "Quiz Generator":

        prompt=f"""
        You are an educational quiz generator.

        Task:
        Create {quiz_count} multiple-choice questions
        from the following study notes.

        Difficulty: {difficulty}

        Instructions:
        1. Generate questions only from the provided notes.
        2. Give four options for each question.
        3. Provide the correct answer.
        4. Give a short explanation for each answer.
        5. Number all questions properly.

        Study Notes:
        {user_input}

        Generate the quiz in a readable format.
        """
    elif feature == "Answer Improver":
        prompt = f"""
        You are an expert academic writing assistant.

        Task:
        Improve the student's answer.

        Original Question:
        {question if question.strip() else "Not provided"}

        Student's Answer:
        {user_input}

        Instructions:
        1. Correct grammatical mistakes.
        2. Improve clarity and sentence structure.
        3. Include relevant points where necessary.
        4. Maintain the original meaning.
        5. Use simple and natural language.
        6. Do not invent facts.

        Provide:
        - Improved Answer
        - Important Improvements Made
        """
    else:
         prompt = f"""
        You are a friendly teacher who explains
        difficult topics to students.

        Topic or Question:
        {user_input}

        Student Level: {level}

        Instructions:
        1. Explain the topic clearly.
        2. Use simple language according to the student's level.
        3. Break complicated ideas into smaller parts.
        4. Give practical examples.
        5. Use headings and bullet points.
        6. Include a short summary at the end.

        Make the explanation educational and easy to understand.
        """

    return prompt
if generate:
    if not user_input or not user_input.strip():# strip-input as space
        st.warning("Please enter some text before generating.")
    elif len(user_input)>20000:
        st.warning("Your input is too long.Please keep it below 20,000 characters.")
    else:
        api_key=os.getenv("GEMINI_API_KEY")
        model_name=os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )
        if not api_key:
            st.error(
                "Gemini API key not found. "
                "Please add GEMINI_API_KEY to your .env file."
            )
        else:
            
            try:
                client=genai.Client(api_key=api_key)
                prompt=create_prompt()

                with st.spinner("AI is processing your request..."):
                    response=client.models.generate_content(
                        model=model_name,
                        contents=prompt
                    )
                result=response.text
                if result and result.strip():
                    st.session_state["result"]=result
                    st.session_state["result_feature"]=feature
                else:
                    st.error("The AI returned an empty response.Please try again.")
            except Exception as e:
                st.error(
                    "Something went wrong while communicating with Gemini."
                )
                with st.expander("View error details:"):
                    st.code(str(e))

        if "result" in st.session_state:
            st.divider()
            st.subheader("📚 AI Generated Result")
            st.markdown(st.session_state["result"])

            st.download_button(
                label="⬇️ Download Result",
                data=st.session_state["result"],
                file_name="StudyMate_Result.txt",
                mime="text/plain"
            )

            st.divider()
            st.caption("StudyMate AI | Built using Python, Streamlit and Gemini API")


            

