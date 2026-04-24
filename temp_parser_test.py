from agents.nodes import query_parser
from agents.state import AgentState

text = 'why it not working this is related insurance and health brother is kidney damaged and I want to admit hime in one best hospital in hyderabad and insurance should should claim upto 50'
state = AgentState({
    'messages': [type('M', (object,), {'content': text})],
    'intent_valid': True,
    'disease': '',
    'location': '',
    'hospitals': [],
    'current_hospital_idx': 0,
    'coverage_results': [],
    'best_hospital': {},
    'final_response': ''
})
parsed = query_parser(state)
print('Parsed disease:', parsed['disease'])
print('Parsed location:', parsed['location'])
