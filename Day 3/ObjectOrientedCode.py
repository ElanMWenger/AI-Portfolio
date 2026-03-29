class AIAssistant: 
    """ AI Assistant Class """

    def __init__(self, api_key, model="gpt-3.5-turbo"):
        self.api_key = api_key
        self.model = model
        self.conversation = []
        self.total_cost=0

    def ask(self, question):

        self.conversation.append({"role": "user", "content": question})

        response = self._call_api()

        self.conversation.append({"role": "assistant", "content": response})

        self._update_cost(len(question), len(response))

        return response
    
    def _call_api(self):

        return "This is API response"
    
    def _update_cost(self, input_length, output_length):

        input_tokens = input_length/4
        output_tokens = output_length/4

        cost = (input_tokens * .0005 + output_tokens * .0015) / 1000

        self.total_cost += cost

    def get_cost(self):
        return f"${self.total_cost:.4f}"
    
    def clear_conversation(self):
        self.conversation = []

assistant = AIAssistant(api_key='my_key')
response = assistant.ask("What is Python?")

print(response)
print(f"Cost so far: {assistant.get_cost()}")