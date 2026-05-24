from utilities import to_obj
from chain_3_1 import search_result_urls_chain

web_search_str = '{"search_query": "Kullu Manali travel guide best attractions and activities", "user_question": "What can I see and do in Kulu Manali in india?"}'

web_search_dict = to_obj(web_search_str)

result_urls_list = search_result_urls_chain.invoke(web_search_dict)
print(result_urls_list)