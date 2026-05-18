import streamlit as st
import requests

class RoboticsAIApp:

    def __init__(self):
        self.API_KEY = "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" #https://console.groq.com/keys BY USING THAT LINK SIGNUP AND MAKE YOUR API AND PASTE JUST KEY 

        self.SYSTEM_PROMPT = """
You are an expert in Mechanical Engineering and Robotics.

You know:
- Newtonian mechanics, kinematics, dynamics
- Robot design and motion planning
- Motors, actuators, sensors
- PID control systems
- AI in robotics

Always explain clearly step-by-step with engineering logic.
"""

    
    # CHAT FUNCTION
    
    def chat(self, user_input):

        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": user_input}
            ],
            "temperature": 0.7
        }

        try:
            response = requests.post(url, headers=headers, json=payload)
            data = response.json()

            if "choices" not in data:
                return f"❌ API ERROR: {data}"

            return data["choices"][0]["message"]["content"]

        except Exception as e:
            return f"❌ ERROR: {str(e)}"


        
    def run(self):

    
        # PAGE UI
        
        st.set_page_config(
            page_title="Robotics AI Assistant",
            page_icon="🤖",
            layout="centered"
        )

        st.markdown("""
<style>
.main {
    background-color: #0E1117;
    color: white;
}

.chat-box {
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 10px;
}

.user-msg {
    background-color: #1F6FEB;
    color: white;
}

.bot-msg {
    background-color: #262730;
    color: white;
}

.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #00FFD1;
}

.subtitle {
    text-align: center;
    color: #AAAAAA;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

        st.markdown('<div class="title">CHAT WITH AI TUTOR</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="subtitle">Mechanical Engineering & Robotics Expert Assistant</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
<style>

/* Full App Background Image */
.stApp {
    background-image: url("https://cdn.pixabay.com/photo/2023/02/11/16/32/ai-generated-7783344_1280.jpg");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/* Dark Overlay for Better Readability */
.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.65);
    z-index: -1;
}

/* Chat Boxes */
.chat-box {
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 12px;
    backdrop-filter: blur(8px);
}

/* User Message */
.user-msg {
    background: rgba(37, 99, 235, 0.85);
    color: white;
}

/* Bot Message */
.bot-msg {
    background: rgba(30, 41, 59, 0.85);
    color: white;
}

/* Title */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #00FFD1;
    text-shadow: 2px 2px 10px black;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #E2E8F0;
    margin-bottom: 30px;
    font-size: 18px;
    text-shadow: 1px 1px 8px black;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(15, 23, 42, 0.9);
    backdrop-filter: blur(10px);
}

/* Input Box */
.stChatInputContainer {
    background: rgba(15, 23, 42, 0.85);
    border-top: 1px solid #334155;
}

/* Buttons */
.stButton button {
    background: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
}

</style>
""", unsafe_allow_html=True)

        
        # SESSION STATE
        
        if "messages" not in st.session_state:
            st.session_state.messages = []

    
        

        for msg in st.session_state.messages:

            if msg["role"] == "user":
                st.markdown(
                    f"""
                    <div class="chat-box user-msg">
                        <b> You:</b><br>{msg["content"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:
                st.markdown(
                    f"""
                    <div class="chat-box bot-msg">
                        <b> Bot:</b><br>{msg["content"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        
        # USER INPUT
        
        user_input = st.chat_input("Ask about robotics, mechanics, PID, AI...")

        if user_input:

            st.session_state.messages.append({
                "role": "user",
                "content": user_input
            })

            st.markdown(
                f"""
                <div class="chat-box user-msg">
                    <b> You:</b><br>{user_input}
                </div>
                """,
                unsafe_allow_html=True
            )

            with st.spinner(" Thinking..."):
                bot_reply = self.chat(user_input)

            st.session_state.messages.append({
                "role": "assistant",
                "content": bot_reply
            })

            st.markdown(
                f"""
                <div class="chat-box bot-msg">
                    <b> Bot:</b><br>{bot_reply}
                </div>
                """,
                unsafe_allow_html=True
            )

        
        # SIDEBAR
        with st.sidebar:
            st.title("⚙️ Settings")

            st.info("""
            This AI assistant specializes in:

            Robotics  
            Mechanical Engineering  
            PID Control  
            Sensors & Motors  
            Motion Planning  
            AI in Robotics
            """)

            if st.button("🗑 Clear Chat"):
                st.session_state.messages = []
                st.rerun()



if __name__ == "__main__":
    app = RoboticsAIApp()
    app.run()