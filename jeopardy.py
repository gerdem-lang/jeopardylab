import streamlit as st

# Initialize game state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'answered' not in st.session_state:
    st.session_state.answered = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = None

# Categories and questions
categories = ["General Knowledge 1", "General Knowledge 2", "Science", "Geography", "History"]

questions = [
    # Row 1 - 100 points
    {"points": 100, "category": 0, "question": "This planet is known as the 'Red Planet.'", "answer": "What is Mars?"},
    {"points": 100, "category": 1, "question": "This animal is known as the 'King of the Jungle.'", "answer": "What is a lion?"},
    {"points": 100, "category": 2, "question": "This continent is the largest in the world.", "answer": "What is Asia?"},
    {"points": 100, "category": 3, "question": "This ocean is the biggest on Earth.", "answer": "What is the Pacific Ocean?"},
    {"points": 100, "category": 4, "question": "This country invented pizza.", "answer": "What is Italy?"},
    # Row 2 - 200 points
    {"points": 200, "category": 0, "question": "This city is the capital of Japan.", "answer": "What is Tokyo?"},
    {"points": 200, "category": 1, "question": "This instrument has black and white keys.", "answer": "What is a piano?"},
    {"points": 200, "category": 2, "question": "This famous painting shows a woman with a mysterious smile.", "answer": "What is the Mona Lisa?"},
    {"points": 200, "category": 3, "question": "This gas do plants use to make food?", "answer": "What is carbon dioxide?"},
    {"points": 200, "category": 4, "question": "This scientist developed the theory of relativity.", "answer": "Who is Albert Einstein?"},
    # Row 3 - 300 points
    {"points": 300, "category": 0, "question": "This river is the longest in the world.", "answer": "What is the Nile?"},
    {"points": 300, "category": 1, "question": "This country has the largest population in the world.", "answer": "What is China?"},
    {"points": 300, "category": 2, "question": "This metal is liquid at room temperature.", "answer": "What is mercury?"},
    {"points": 300, "category": 3, "question": "This language has the most native speakers globally.", "answer": "What is Mandarin Chinese?"},
    {"points": 300, "category": 4, "question": "This planet is closest to the Sun.", "answer": "What is Mercury?"},
    # Row 4 - 400 points
    {"points": 400, "category": 0, "question": "This war was fought between the North and the South regions of the United States.", "answer": "What is the American Civil War?"},
    {"points": 400, "category": 1, "question": "This scientist discovered gravity after observing a falling apple.", "answer": "Who is Isaac Newton?"},
    {"points": 400, "category": 2, "question": "This European city is known for its canals and gondolas.", "answer": "What is Venice?"},
    {"points": 400, "category": 3, "question": "This continent has the most countries.", "answer": "What is Africa?"},
    {"points": 400, "category": 4, "question": "This element has the chemical symbol 'O.'", "answer": "What is oxygen?"},
    # Row 5 - 500 points
    {"points": 500, "category": 0, "question": "This ancient wonder was located in Babylon and may have never truly existed.", "answer": "What are the Hanging Gardens?"},
    {"points": 500, "category": 1, "question": "This country is both in Europe and Asia.", "answer": "What is Turkey?"},
    {"points": 500, "category": 2, "question": "This scientist proposed the three laws of motion.", "answer": "Who is Isaac Newton?"},
    {"points": 500, "category": 3, "question": "This island nation is the largest in the world.", "answer": "What is Greenland?"},
    {"points": 500, "category": 4, "question": "This empire was ruled by Genghis Khan.", "answer": "What is the Mongol Empire?"},
]

# CSS for Jeopardy board
st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        height: 80px;
        font-size: 32px;
        font-weight: bold;
        background-color: #2937b5;
        color: white;
        border: 3px solid black;
    }
    .stButton > button:hover {
        background-color: #1e2a80;
        color: white;
    }
    .category-header {
        background-color: #2937b5;
        color: white;
        padding: 15px;
        text-align: center;
        font-size: 18px;
        font-weight: bold;
        border: 3px solid black;
        margin-bottom: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Title and score
st.title("🎮 JEOPARDY")
st.write(f"**Score: ${st.session_state.score}**")
st.markdown("---")

# If no question is selected, show the board
if st.session_state.current_question is None:
    # Show categories
    cols = st.columns(5)
    for i, cat in enumerate(categories):
        with cols[i]:
            st.markdown(f'<div class="category-header">{cat}</div>', unsafe_allow_html=True)
    
    # Show question board (5 rows x 5 columns)
    for point_value in [100, 200, 300, 400, 500]:
        cols = st.columns(5)
        for cat_idx in range(5):
            with cols[cat_idx]:
                # Find question for this cell
                q_idx = None
                for idx, q in enumerate(questions):
                    if q['points'] == point_value and q['category'] == cat_idx:
                        q_idx = idx
                        break
                
                if q_idx is not None and q_idx not in st.session_state.answered:
                    if st.button(f"${point_value}", key=f"btn_{q_idx}"):
                        st.session_state.current_question = q_idx
                        st.rerun()
                else:
                    st.button("✓", key=f"done_{point_value}_{cat_idx}", disabled=True)

# If a question is selected, show it full screen
else:
    q_idx = st.session_state.current_question
    q = questions[q_idx]
    
    st.markdown(f"<h1 style='text-align: center; color: #2937b5;'>${q['points']}</h1>", unsafe_allow_html=True)
    st.markdown(f"<h2 style='text-align: center; padding: 50px;'>{q['question']}</h2>", unsafe_allow_html=True)
    
    # Answer input
    user_answer = st.text_input("Your answer:", key="answer_input", label_visibility="collapsed")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Submit Answer", type="primary", use_container_width=True):
            # Clean up answers for comparison
            correct = q['answer'].lower().replace("what is ", "").replace("who is ", "").replace("what are ", "").replace("?", "").strip()
            user = user_answer.lower().replace("what is ", "").replace("who is ", "").replace("what are ", "").replace("?", "").strip()
            
            # Check answer
            if correct in user or user in correct:
                st.session_state.score += q['points']
                st.success(f"✅ Correct! The answer is: {q['answer']}")
                st.balloons()
            else:
                st.error(f"❌ Wrong! The correct answer was: {q['answer']}")
            
            st.session_state.answered.append(q_idx)
            st.session_state.current_question = None
            st.rerun()
    
    with col2:
        if st.button("Back to Board", use_container_width=True):
            st.session_state.current_question = None
            st.rerun()

# Game over
if len(st.session_state.answered) == 25:
    st.markdown("---")
    st.success(f"🎉 Game Complete! Final Score: ${st.session_state.score} out of $7,500")
    if st.button("Play Again"):
        st.session_state.score = 0
        st.session_state.answered = []
        st.session_state.current_question = None
        st.rerun()