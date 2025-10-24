import os
import openai
import gradio as gr

# Load API key securely from environment variable
# Run this once in your terminal:  export OPENAI_API_KEY="your_api_key_here"
openai.api_key = os.getenv("OPENAI_API_KEY")

# Default prompt for the assistant
SYSTEM_PROMPT = (
    "You are a helpful, creative, and friendly AI assistant. "
    "Engage naturally in conversation, give clear and concise answers, "
    "and provide explanations when needed."
)

def openai_chat(messages):
    """
    Helper function to call the OpenAI ChatCompletion API.
    """
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # you can change this to gpt-4-turbo if you have access
            messages=messages,
            temperature=0.7,
            max_tokens=300,
        )
        return response.choices[0].message["content"].strip()
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

def chatgpt_clone(user_input, chat_history):
    """
    Handles conversation flow between user and AI.
    """
    chat_history = chat_history or []
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    for user, bot in chat_history:
        messages.append({"role": "user", "content": user})
        messages.append({"role": "assistant", "content": bot})

    messages.append({"role": "user", "content": user_input})

    output = openai_chat(messages)
    chat_history.append((user_input, output))

    return chat_history, chat_history


# Build Gradio interface
with gr.Blocks(theme="soft", title="ChatGPT Clone") as demo:
    gr.Markdown(
        """
        <h1 style="text-align: center;">🤖 ChatGPT Clone with OpenAI API & Gradio</h1>
        <p style="text-align: center;">Built using <b>Python</b>, <b>Gradio</b>, and <b>OpenAI API</b></p>
        """
    )
    
    chatbot = gr.Chatbot(height=500)
    msg = gr.Textbox(placeholder="Type your message here...")
    state = gr.State()

    with gr.Row():
        submit = gr.Button("Send", variant="primary")
        clear = gr.Button("Clear Chat")

    submit.click(chatgpt_clone, inputs=[msg, state], outputs=[chatbot, state])
    clear.click(lambda: ([], []), None, [chatbot, state])

# Launch the app
demo.launch(debug=True)
