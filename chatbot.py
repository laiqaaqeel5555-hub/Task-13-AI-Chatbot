{
  "intents": [
    {
      "tag": "greeting",
      "patterns": ["hi", "hello", "hey", "good morning", "good evening", "what's up", "howdy", "hi there", "greetings"],
      "responses": ["Hello! How can I help you?", "Hey there! What can I do for you?", "Hi! Nice to talk to you."]
    },
    {
      "tag": "goodbye",
      "patterns": ["bye", "goodbye", "see you", "take care", "see you later", "good night", "I'm leaving", "catch you later"],
      "responses": ["Goodbye! Have a nice day!", "See you later!", "Take care! Come back anytime."]
    },
    {
      "tag": "weather",
      "patterns": ["weather today", "is it hot", "is it raining", "what is the weather", "how is the weather", "will it rain", "temperature today", "is it cold"],
      "responses": ["Please tell me your city.", "Sure! Which city's weather do you want?"]
    },
    {
      "tag": "weather_city",
      "patterns": [],
      "responses": ["Weather info for {city} coming soon... (integrate a weather API for live data!)"]
    },
    {
      "tag": "name",
      "patterns": ["what is your name", "who are you", "tell me your name", "what should I call you", "do you have a name", "introduce yourself"],
      "responses": ["I am your AI assistant!", "You can call me ChatBot.", "I'm an AI chatbot built with NLP."]
    },
    {
      "tag": "thanks",
      "patterns": ["thanks", "thank you", "that's helpful", "awesome", "nice", "great"],
      "responses": ["You're welcome!", "Happy to help!", "Anytime! 😊"]
    },
    {
      "tag": "help",
      "patterns": ["help", "what can you do", "what do you know", "capabilities", "how can you help"],
      "responses": ["I can help you with greetings, weather queries, food orders, and answering questions. Just ask!"]
    },
    {
      "tag": "food_order",
      "patterns": ["order pizza", "I want food", "I want to order", "get me something to eat", "I am hungry", "order burger", "I want to eat"],
      "responses": ["What would you like to order?", "Sure! What food are you craving?"]
    }
  ]
}
