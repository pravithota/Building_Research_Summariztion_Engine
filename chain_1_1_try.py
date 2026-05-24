from chain_1_1 import assistant_instructions_chain

# test chain invocation
question = 'What can I see and do in the Kulu Manali in india?'

assistant_instructions = assistant_instructions_chain.invoke(question)
print(assistant_instructions)