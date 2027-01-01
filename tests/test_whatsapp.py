from app.agent.whatsapp import send_whatsapp_message

result = send_whatsapp_message(
    to="917240017609",  # Replace with your verified number
    message="Hey! AURA is officially connected to WhatsApp 🚀"
)

print("Final result:", result)