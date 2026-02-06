User opens the browser and goes to 127.0.0.1:5000

Flask server receives the request

Flask loads and sends index.html to the browser

The chat UI (header, chat box, input field, send button) is displayed

A default welcome message from the AI is shown

User types a message in the input box

User clicks Send or presses Enter

The message is sent from the browser to the /chat route

Flask receives the user message

Flask forwards the message to the Gemini AI model

Gemini processes the message and generates a response

Flask receives the AI response

Flask sends the response back to the browser

The browser displays the AI reply in the chat box

The chat continues with each new message
