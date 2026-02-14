import streamlit as st

# 🌟 Kids Bible Quiz App in Streamlit 🌟

# Step 1: Page setup
st.set_page_config(page_title="Kids Bible Quiz", page_icon="📖")

st.title("🌟 Kids Bible Quiz 🌟")
st.write("Choose the correct answer for each question:")

# Step 2: Quiz data
quiz = [
    {"question": "1. What is the first book of the Old Testament?",
     "options": ["Genesis", "Exodus", "Leviticus", "Numbers"], "answer": "Genesis"},
    {"question": "2. Who built the ark to survive the flood?",
     "options": ["Moses", "Noah", "Abraham", "David"], "answer": "Noah"},
    {"question": "3. Who was thrown into the lion's den?",
     "options": ["Daniel", "Jonah", "Joseph", "Samuel"], "answer": "Daniel"},
    {"question": "4. Who led the Israelites out of Egypt?",
     "options": ["Joshua", "Moses", "Aaron", "Caleb"], "answer": "Moses"},
    {"question": "5. What did David use to defeat Goliath?",
     "options": ["Sword", "Sling and stone", "Spear", "Bow and arrow"], "answer": "Sling and stone"},
    {"question": "6. Who was swallowed by a big fish?",
     "options": ["Peter", "Jonah", "Elijah", "Paul"], "answer": "Jonah"},
    {"question": "7. How many days and nights did it rain during the flood?",
     "options": ["20", "30", "40", "50"], "answer": "40"},
    {"question": "8. Who was the mother of Jesus?",
     "options": ["Elizabeth", "Mary", "Martha", "Ruth"], "answer": "Mary"},
    {"question": "9. What is the shortest verse in the Bible?",
     "options": ["Jesus wept", "Pray without ceasing", "God is love", "Love your neighbor"], "answer": "Jesus wept"},
    {"question": "10. Who interpreted Pharaoh’s dreams?",
     "options": ["Moses", "Joseph", "Daniel", "Samuel"], "answer": "Joseph"},
    {"question": "11. What did Jesus feed 5000 people with?",
     "options": ["Bread and fish", "Water and wine", "Manna", "Olives"], "answer": "Bread and fish"},
    {"question": "12. Who betrayed Jesus for 30 pieces of silver?",
     "options": ["Peter", "Judas", "John", "Thomas"], "answer": "Judas"}
]

# Step 3: Initialize session_state keys
if "current_question" not in st.session_state:
    st.session_state.current_question = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "quiz_done" not in st.session_state:
    st.session_state.quiz_done = False

# Step 4: Function to check answer
def check_answer(selected_option):
    current_q = quiz[st.session_state.current_question]
    if selected_option == current_q["answer"]:
        st.session_state.score += 1
        st.success(f"✅ Correct! {selected_option} is right!")
    else:
        st.error(f"❌ Incorrect! The correct answer is: {current_q['answer']}")
    
    st.session_state.current_question += 1
    if st.session_state.current_question >= len(quiz):
        st.session_state.quiz_done = True
    
    st.experimental_rerun()  # Refresh the app to show next question

# Step 5: Display question or final score
if not st.session_state.quiz_done:
    current_q = quiz[st.session_state.current_question]
    
    # Progress bar
    progress = (st.session_state.current_question) / len(quiz)
    st.progress(progress)
    
    st.subheader(f"Question {st.session_state.current_question + 1} of {len(quiz)}")
    st.write(current_q["question"])
    
    # Display options as buttons with emojis
    for option in current_q["options"]:
        if st.button(f"📌 {option}", key=f"{st.session_state.current_question}_{option}"):
            check_answer(option)
else:
    st.write("🎉 **Quiz Completed!**")
    st.write(f"Your final score: **{st.session_state.score} / {len(quiz)}**")
    
    # Balloons if perfect score
    if st.session_state.score == len(quiz):
        st.balloons()
    
    # Restart button
    if st.button("🔄 Restart Quiz"):
        st.session_state.current_question = 0
        st.session_state.score = 0
        st.session_state.quiz_done = False
        st.experimental_rerun()