from chain_5_1 import web_research_chain

# test chain invocation
question = 'What I can see and do in Kullu Manali in india?'

web_research_report = web_research_chain.invoke(question)
print(web_research_report)