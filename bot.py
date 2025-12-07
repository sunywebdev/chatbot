# bot.py

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

chatbot = ChatBot("EduBot")

trainer = ListTrainer(chatbot)
trainer.train([
    "Hello",
    "Hi! I'm EduBot, your education assistant. How can I help you today?",
])
trainer.train([
    "What can you help me with?",
    "I can help with learning resources, study tips, programming guidance, and educational advice!",
])
trainer.train([
    "How do I start learning programming?",
    "Start with Python! It's beginner-friendly. Learn basics, practice daily, and build small projects.",
])
trainer.train([
    "What is data science?",
    "Data science combines statistics, programming, and domain knowledge to extract insights from data.",
])
trainer.train([
    "Tell me about online learning",
    "Online learning offers flexible, accessible education through courses, videos, and interactive platforms.",
])
trainer.train([
    "How can I improve my grades?",
    "Study consistently, take good notes, practice problems, ask questions, and review regularly!",
])

exit_conditions = (":q", "quit", "exit")
while True:
    query = input("> ")
    if query in exit_conditions:
        break
    else:
        print(f"🎓 {chatbot.get_response(query)}")
